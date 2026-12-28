"""Deterministic integrity checks for a structurally valid niche profile."""

from math import isclose
from pathlib import Path

from .models import Severity, ValidationIssue, ValidationResult

# Cross-profile evidence IDs and creative-group labels are deliberately excluded.
REFERENCE_TYPES = {
    "niche_id": "niches",
    "niche_ids": "niches",
    "selected_niche_id": "niches",
    "recommended_niche_ids": "niches",
    "source_ids": "sources",
    "upstream_source_ids": "sources",
    "evidence_ids": "evidence",
    "input_evidence_ids": "evidence",
    "decision_evidence_ids": "evidence",
    "selected_evidence_id": "evidence",
    "revenue_signals": "evidence",
    "creator_id": "creators",
    "creator_ids": "creators",
    "publication_id": "publications",
    "publication_ids": "publications",
    "excluded_publication_id": "publications",
    "collection_sample_ids": "collection_samples",
    "parent_sample_id": "collection_samples",
    "analytical_group_id": "analytical_groups",
    "metric_ids": "metrics",
    "input_metric_ids": "metrics",
    "baseline_metric_id": "metrics",
    "multiplier_metric_id": "metrics",
    "prevalence_metric_id": "metrics",
    "inspection_coverage_metric_id": "metrics",
    "finding_ids": "findings",
    "pattern_ids": "patterns",
    "production_feasibility_id": "production_feasibility",
    "production_feasibility_ids": "production_feasibility",
    "requirement_id": "requirements",
    "requirement_ids": "requirements",
    "license_requirement_ids": "requirements",
    "cost_ids": "costs",
    "risk_ids": "risks",
    "hypothesis_ids": "hypotheses",
}

ROOT_COLLECTIONS = (
    "niches",
    "sources",
    "evidence",
    "evidence_conflicts",
    "creators",
    "publications",
    "collection_samples",
    "analytical_groups",
    "metrics",
    "performance_classifications",
    "findings",
    "patterns",
    "production_feasibility",
    "risks",
    "recommendations",
    "hypotheses",
)

# These fields contain arbitrary values or identifiers from other profiles.
OPAQUE_FIELDS = {"original_value", "normalized_value", "reuse_origin"}


def records(profile):
    for name in ROOT_COLLECTIONS:
        for item in profile[name]:
            yield name, item

    for name in ("models", "requirements", "costs", "cost_estimates"):
        for item in profile["monetization"][name]:
            yield name, item
            if name == "models":
                for route in item["eligibility_routes"]:
                    yield "eligibility_routes", route


def walk_objects(value, location="$"):
    if isinstance(value, dict):
        yield location, value
        for key, child in value.items():
            if key not in OPAQUE_FIELDS:
                yield from walk_objects(child, f"{location}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk_objects(child, f"{location}[{index}]")


def validate_semantics(profile: dict, path: Path) -> ValidationResult:
    result = ValidationResult("Integridade semântica do perfil")

    def issue(code, message):
        result.add_issue(ValidationIssue(Severity.ERROR, code, message, path))

    index = {}
    for group, item in records(profile):
        identifier = item["id"]
        if identifier in index:
            issue("SEM001", f"Identificador duplicado: {identifier}")
        else:
            index[identifier] = (group, item)

    def get(identifier, group):
        record = index.get(identifier)
        return record[1] if record and record[0] == group else None

    for location, obj in walk_objects(profile):
        for field, group in REFERENCE_TYPES.items():
            if field not in obj or obj[field] is None:
                continue
            references = obj[field] if isinstance(obj[field], list) else [obj[field]]
            for identifier in references:
                if get(identifier, group) is None:
                    issue(
                        "SEM002",
                        f"{location}.{field}: referência inválida a "
                        f"{group}: {identifier}",
                    )

        if obj.get("subject_id") is not None and obj["subject_id"] not in index:
            issue("SEM002", f"{location}.subject_id: registro inexistente")

        if (
            obj.get("start_date")
            and obj.get("end_date")
            and obj["start_date"] > obj["end_date"]
        ):
            issue("SEM003", f"{location}: período invertido")

    check_cycles(profile, issue)
    check_relationships(profile, get, issue)
    check_performance(profile, get, issue)
    check_monetization(profile, get, issue)
    return result


def check_cycles(profile, issue):
    dependencies = (
        ("evidence", "input_evidence_ids"),
        ("sources", "upstream_source_ids"),
        ("metrics", "input_metric_ids"),
        ("collection_samples", "parent_sample_id"),
    )
    for collection, field in dependencies:
        graph = {}
        for item in profile[collection]:
            refs = item.get(field) or []
            graph[item["id"]] = refs if isinstance(refs, list) else [refs]

        # Iterative traversal avoids recursion limits on long evidence chains.
        state = {}
        for start in graph:
            if start in state:
                continue
            stack = [(start, False)]
            while stack:
                node, leaving = stack.pop()
                if leaving:
                    state[node] = 2
                    continue
                if state.get(node) == 1:
                    issue("SEM004", f"Dependência circular em {collection}: {node}")
                    continue
                if node not in graph or state.get(node) == 2:
                    continue
                state[node] = 1
                stack.append((node, True))
                stack.extend((target, False) for target in graph[node])


def check_relationships(profile, get, issue):
    selected = get(profile["selection"]["selected_niche_id"], "niches")
    if selected and selected["evaluation_status"] == "excluded":
        issue("SEM005", "O nicho selecionado está marcado como excluído")

    for conflict in profile["evidence_conflicts"]:
        chosen = conflict["selected_evidence_id"]
        if chosen is not None and chosen not in conflict["evidence_ids"]:
            issue("SEM006", f"{conflict['id']}: evidência selecionada fora do conflito")

    native = set()
    for creator in profile["creators"]:
        if creator["native_id"] is None:
            continue
        key = ("creator", creator["platform"], creator["native_id"])
        if key in native:
            issue("SEM007", f"{creator['id']}: identificador nativo duplicado")
        native.add(key)

    for publication in profile["publications"]:
        creator = get(publication["creator_id"], "creators")
        if creator and publication["native_id"] is not None:
            key = ("publication", creator["platform"], publication["native_id"])
            if key in native:
                issue("SEM007", f"{publication['id']}: identificador nativo duplicado")
            native.add(key)

        for identifier in publication["collection_sample_ids"]:
            sample = get(identifier, "collection_samples")
            if sample and (
                sample["creator_id"] != publication["creator_id"]
                or sample["platform_format"] != publication["platform_format"]
            ):
                issue(
                    "SEM008", f"{publication['id']}: amostra incompatível: {identifier}"
                )

    for group in profile["analytical_groups"]:
        for identifier in group["publication_ids"]:
            publication = get(identifier, "publications")
            if publication is None:
                continue
            creator = get(publication["creator_id"], "creators")
            if (
                group["creator_ids"]
                and publication["creator_id"] not in group["creator_ids"]
            ):
                issue("SEM009", f"{group['id']}: publicação de criador fora do grupo")
            if (
                creator
                and group["platform"]
                and creator["platform"] != group["platform"]
            ):
                issue("SEM009", f"{group['id']}: publicação de plataforma incompatível")
            if (
                group["platform_formats"]
                and publication["platform_format"] not in group["platform_formats"]
            ):
                issue("SEM009", f"{group['id']}: formato de publicação incompatível")


def check_performance(profile, get, issue):
    for metric in profile["metrics"]:
        label = metric["id"]
        valid = metric["sample_size"]
        eligible = metric["eligible_sample_size"]
        coverage = metric["coverage"]
        if valid is not None and eligible is not None:
            if valid > eligible:
                issue("SEM010", f"{label}: observações válidas excedem itens elegíveis")
            if eligible == 0 and coverage is not None:
                issue("SEM010", f"{label}: cobertura sem itens elegíveis")
            elif (
                eligible > 0
                and coverage is not None
                and not isclose(coverage, 100 * valid / eligible, abs_tol=0.5)
            ):
                issue("SEM010", f"{label}: cobertura incompatível com os totais")

        if (
            metric["baseline_method"] == "leave_one_out"
            and metric["excluded_publication_id"] in metric.get("publication_ids", [])
        ):
            issue("SEM011", f"{label}: publicação excluída integra o baseline")

        if metric["role"] == "performance_multiplier" and metric["value"] is not None:
            baseline = get(metric["baseline_metric_id"], "metrics")
            if baseline and (
                baseline["role"] != "baseline"
                or baseline["value"] is None
                or baseline["value"] <= 0
            ):
                issue("SEM011", f"{label}: multiplicador sem baseline positivo")

    for classification in profile["performance_classifications"]:
        multiplier = get(classification["multiplier_metric_id"], "metrics")
        if not multiplier:
            continue
        label = classification["id"]
        value = multiplier["value"]
        status = classification["outperformance_status"]
        threshold = classification["threshold_multiplier"]
        if (
            multiplier["role"] != "performance_multiplier"
            or multiplier["baseline_metric_id"] != classification["baseline_metric_id"]
        ):
            issue("SEM012", f"{label}: multiplicador incompatível com a classificação")
        if status != "undetermined" and value is None:
            issue("SEM012", f"{label}: classificação sem multiplicador disponível")
        elif value is not None:
            if (status == "at_or_below_baseline" and value > 1) or (
                status in ("above_baseline", "notable_outperformance") and value <= 1
            ):
                issue("SEM012", f"{label}: classificação contradiz o multiplicador")
            if (
                status == "notable_outperformance"
                and threshold is not None
                and value < threshold
            ):
                issue("SEM012", f"{label}: multiplicador abaixo do limiar declarado")


def check_monetization(profile, get, issue):
    for model in profile["monetization"]["models"]:
        for route in model["eligibility_routes"]:
            ids = [item["requirement_id"] for item in route["requirement_assessments"]]
            if len(ids) != len(set(ids)) or not set(ids).issubset(
                route["requirement_ids"]
            ):
                issue("SEM013", f"{route['id']}: avaliações incompatíveis com a rota")

    for feasibility in profile["production_feasibility"]:
        for identifier in feasibility["license_requirement_ids"]:
            requirement = get(identifier, "requirements")
            if requirement and requirement["category"] != "commercial_license":
                issue(
                    "SEM013", f"{feasibility['id']}: requisito não é licença comercial"
                )

    for estimate in profile["monetization"]["cost_estimates"]:
        total = estimate["total_cost_including_labor_per_publication"]
        direct = estimate["direct_cost_per_publication"]
        labor = estimate["labor_cost_per_publication"]
        if (
            total is not None
            and direct is not None
            and labor is not None
            and not isclose(total, direct + labor, abs_tol=0.02)
        ):
            issue("SEM014", f"{estimate['id']}: custo total incoerente")

"""Structural validation for niche-benchmark profiles."""

import json
from pathlib import Path

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError
from referencing import Registry
from referencing.exceptions import Unresolvable

from .models import Severity, ValidationIssue, ValidationResult
from .profile_semantics import validate_semantics


def reject_constant(value):
    raise ValueError(f"Valor JSON não permitido: {value}")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Propriedade JSON duplicada: {key}")
        result[key] = value
    return result


def read_json(path):
    return json.loads(
        path.read_text(encoding="utf-8"),
        parse_constant=reject_constant,
        object_pairs_hook=unique_object,
    )


def validate_profile(
    profile_path: Path,
    schema_path: Path,
    *,
    structural_only: bool = False,
) -> list[ValidationResult]:
    result = ValidationResult("Estrutura do perfil")

    def issue(code, path, message, line=None):
        result.add_issue(ValidationIssue(Severity.ERROR, code, message, path, line))

    for kind, path in (("schema", schema_path), ("profile", profile_path)):
        try:
            document = read_json(path)
        except json.JSONDecodeError as exc:
            issue("PRF001", path, exc.msg, exc.lineno)
            return [result]
        except (OSError, UnicodeError, ValueError) as exc:
            issue("PRF001", path, str(exc))
            return [result]
        if kind == "schema":
            schema = document
        else:
            profile = document

    # The caller supplies the canonical local Draft 2020-12 contract.
    # Empty registry disallows automatic retrieval of remote references.
    try:
        if not isinstance(schema, dict) or schema.get("$schema") != (
            "https://json-schema.org/draft/2020-12/schema"
        ):
            issue("PRF002", schema_path, "Esperado o contrato Draft 2020-12")
            return [result]
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(
            schema,
            format_checker=Draft202012Validator.FORMAT_CHECKER,
            registry=Registry(),
        )
        for exc in validator.iter_errors(profile):
            location = "$" + "".join(
                f"[{part}]" if isinstance(part, int) else f".{part}"
                for part in exc.absolute_path
            )
            issue("PRF003", profile_path, f"{location}: {exc.message}")
    except (SchemaError, Unresolvable) as exc:
        issue("PRF002", schema_path, str(exc))

    if not result.passed or structural_only:
        return [result]
    return [result, validate_semantics(profile, profile_path)]

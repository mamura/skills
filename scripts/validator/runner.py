import zlib
from pathlib import Path
from zipfile import BadZipFile, ZipFile

from .models import ValidationResult
from .rules.checks import (
    AgentRule,
    FrontmatterRule,
    LinksRule,
    StructureRule,
    check_links,
    error,
)
from .rules.schemas import SchemaRule


def discover(root: Path):
    # A category contains skill directories, including those missing SKILL.md.
    reserved = {
        "tests",
        "scripts",
        "dist",
        "docs",
        "assets",
        "node_modules",
        "venv",
        "__pycache__",
    }

    return sorted(
        p
        for p in root.glob("*/*")
        if p.is_dir()
        and p.parent.name not in reserved
        and not any(
            part.startswith(".")
            for part in p.relative_to(root).parts
        )
    )


def validate_skill(path: Path, root: Path):
    rules = [
        StructureRule(),
        FrontmatterRule(),
        AgentRule(),
        LinksRule(root),
    ]

    if (path / "schemas").exists():
        rules.append(SchemaRule())

    for rule in rules:
        try:
            result = rule.validate(path)
        except (OSError, UnicodeError) as exc:
            result = ValidationResult(rule.name)
            error(result, path, "IO001", str(exc))

        yield result

        if isinstance(rule, StructureRule) and not result.passed:
            break


def repository_checks(root):
    result = ValidationResult("Links do repositório")

    for doc in [
        root / "README.md",
        *sorted((root / "tests").glob("*.md")),
    ]:
        if doc.is_file():
            list(check_links(doc, root.resolve(), result))

    return result


def check_package(root):
    result = ValidationResult("ZIP de problem-solving")

    path = root / "dist/problem-solving.zip"
    src = root / "business/problem-solving"

    files = [
        src / "SKILL.md",
        src / "agents/openai.yaml",
        *(src / "references").glob("*.md"),
    ]

    expected = {
        f"problem-solving/{p.relative_to(src)}": p
        for p in files
    }

    expected["problem-solving/LICENSE"] = root / "LICENSE"

    try:
        with ZipFile(path) as archive:
            if sorted(archive.namelist()) != sorted(expected):
                error(
                    result,
                    path,
                    "ZIP001",
                    "Arquivos ausentes, duplicados ou inesperados",
                )
            else:
                for name, source in expected.items():
                    if (
                        archive.getinfo(name).file_size
                        != source.stat().st_size
                        or archive.read(name) != source.read_bytes()
                    ):
                        error(
                            result,
                            path,
                            "ZIP002",
                            f"Conteúdo desatualizado: {name}",
                        )

    except (
        BadZipFile,
        OSError,
        RuntimeError,
        EOFError,
        zlib.error,
    ) as exc:
        error(
            result,
            path,
            "ZIP003",
            f"Pacote inválido: {exc}",
        )

    return result
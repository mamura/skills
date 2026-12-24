import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt

from ..models import Severity, ValidationIssue, ValidationResult
from .base import ValidationRule


def error(result, path, code, message, line=None):
    result.add_issue(ValidationIssue(Severity.ERROR, code, message, path, line))


class StructureRule(ValidationRule):
    name = "Estrutura"

    def validate(self, skill_path: Path) -> ValidationResult:
        result = ValidationResult(self.name)
        if not skill_path.is_dir():
            error(result, skill_path, "STR001", "Diretório inexistente ou inválido")
            return result
        entry = skill_path / "SKILL.md"
        if not entry.is_file():
            error(result, entry, "STR002", "Arquivo obrigatório ausente")
        for name in ("references", "agents", "scripts", "assets"):
            folder = skill_path / name
            if folder.exists() and not folder.is_dir():
                error(result, folder, "STR003", "Esperado um diretório")
        return result


def read_mapping(text, path, result, offset=0):
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        mark = getattr(exc, "problem_mark", None)
        error(
            result,
            path,
            "YML001",
            "YAML inválido",
            mark.line + 1 + offset if mark else None,
        )
        return {}
    if not isinstance(data, dict):
        error(result, path, "YML002", "Esperado um mapa YAML")
        return {}
    return data


class FrontmatterRule(ValidationRule):
    name = "Frontmatter e nome"

    def validate(self, skill_path: Path) -> ValidationResult:
        result = ValidationResult(self.name)
        path = skill_path / "SKILL.md"
        lines = path.read_text(encoding="utf-8").splitlines()
        if not lines or lines[0] != "---" or "---" not in lines[1:]:
            error(result, path, "FMT001", "Frontmatter ausente ou incompleto", 1)
            return result
        end = lines.index("---", 1)
        data = read_mapping("\n".join(lines[1:end]), path, result, 1)
        if result.errors:
            return result
        name = data.get("name")
        if (
            not isinstance(name, str)
            or len(name) > 64
            or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
        ):
            error(
                result,
                path,
                "NAM001",
                "Use até 64 letras minúsculas, dígitos e hífens simples",
            )
        elif name != skill_path.name:
            error(result, path, "NAM002", "O nome deve corresponder à pasta")
        desc = data.get("description")
        if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
            error(
                result, path, "FMT002", "Descrição obrigatória de até 1024 caracteres"
            )
        if not any(s.strip() for s in lines[end + 1 :]):
            error(result, path, "FMT003", "Instruções ausentes")
        return result


class AgentRule(ValidationRule):
    name = "Configuração do agente"

    def validate(self, skill_path: Path) -> ValidationResult:
        result = ValidationResult(self.name)
        path = skill_path / "agents/openai.yaml"
        if path.exists():
            data = read_mapping(path.read_text(encoding="utf-8"), path, result)
            interface = data.get("interface", {})
            if not isinstance(interface, dict):
                error(result, path, "AGT001", "interface deve ser um mapa")
            else:
                for key in ("display_name", "short_description", "default_prompt"):
                    if key in interface and not isinstance(interface[key], str):
                        error(result, path, "AGT002", f"interface.{key} deve ser texto")
        return result


def links(path):
    text = path.read_text(encoding="utf-8")
    # Ignore YAML, fenced code and inline code. Keep original line numbers.
    if path.name == "SKILL.md" and text.startswith("---\n"):
        text = re.sub(
            r"\A---\n.*?^---$",
            lambda m: "\n" * m[0].count("\n"),
            text,
            count=1,
            flags=re.DOTALL | re.MULTILINE,
        )
    for block in MarkdownIt("commonmark").enable("table").parse(text):
        if block.type != "inline":
            continue
        line = block.map[0] + 1 if block.map else None
        for child in block.children or []:
            if child.type in ("softbreak", "hardbreak") and line:
                line += 1
            if child.type in ("link_open", "image"):
                yield (
                    line,
                    child.attrGet("href" if child.type == "link_open" else "src"),
                )


def check_links(path, root, result):
    for line, href in links(path):
        try:
            url = urlsplit(href)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (path.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(root) or not target.exists():
                error(result, path, "LNK001", f"Destino inválido: {href}", line)
                continue
            yield line, target
        except (ValueError, OSError, RuntimeError):
            error(result, path, "LNK002", f"Caminho inválido: {href}", line)


class LinksRule(ValidationRule):
    name = "Links e referências"

    def __init__(self, root):
        self.root = root.resolve()

    def validate(self, skill_path: Path) -> ValidationResult:
        result = ValidationResult(self.name)
        refs = (skill_path / "references").resolve()
        used = set()
        for path in sorted(skill_path.rglob("*.md")):
            if not path.is_file():
                continue
            for line, target in check_links(path, self.root, result):
                if (
                    path == skill_path / "SKILL.md"
                    and target.is_relative_to(refs)
                    and target.is_file()
                ):
                    if target in used:
                        error(
                            result,
                            path,
                            "REF001",
                            f"Referência repetida: {target.name}",
                            line,
                        )
                    used.add(target)
        for guide in sorted(refs.rglob("*.md")):
            if guide.resolve() not in used:
                result.add_issue(
                    ValidationIssue(
                        Severity.WARNING,
                        "REF002",
                        "Guia sem link direto no SKILL.md",
                        guide,
                    )
                )
        return result

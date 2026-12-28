import json
from pathlib import Path

from jsonschema.exceptions import SchemaError
from jsonschema.validators import validator_for

from ..models import ValidationResult
from .base import ValidationRule
from .checks import error


class SchemaRule(ValidationRule):
    name = "JSON Schemas"

    def validate(self, skill_path: Path) -> ValidationResult:
        result = ValidationResult(self.name)
        folder = skill_path / "schemas"

        if not folder.exists():
            return result

        if not folder.is_dir():
            error(
                result,
                folder,
                "SCH001",
                "Esperado um diretório",
            )
            return result

        schemas = sorted(folder.rglob("*.schema.json"))

        if not schemas:
            error(
                result,
                folder,
                "SCH002",
                "Nenhum arquivo JSON Schema encontrado",
            )
            return result

        for path in schemas:
            self.validate_schema(path, result)

        return result

    def validate_schema(
        self,
        path: Path,
        result: ValidationResult,
    ) -> None:
        try:
            schema = json.loads(
                path.read_text(encoding="utf-8")
            )
        except json.JSONDecodeError as exc:
            error(
                result,
                path,
                "SCH003",
                f"JSON inválido: {exc.msg}",
                exc.lineno,
            )
            return

        if not isinstance(schema, dict):
            error(
                result,
                path,
                "SCH004",
                "Esperado um objeto JSON Schema",
            )
            return

        dialect = schema.get("$schema")

        if not isinstance(dialect, str) or not dialect.strip():
            error(
                result,
                path,
                "SCH005",
                "Dialeto JSON Schema não declarado",
            )
            return

        validator = validator_for(schema, default=None)

        if validator is None:
            error(
                result,
                path,
                "SCH006",
                f"Dialeto JSON Schema não suportado: {dialect}",
            )
            return

        try:
            validator.check_schema(schema)
        except SchemaError as exc:
            location = ".".join(
                str(part) for part in exc.absolute_path
            )

            message = exc.message

            if location:
                message = f"{location}: {message}"

            error(
                result,
                path,
                "SCH007",
                message,
            )
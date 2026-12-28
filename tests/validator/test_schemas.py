import json
from pathlib import Path

import pytest

from scripts.validator.rules.schemas import SchemaRule
from scripts.validator.runner import validate_skill


ROOT = Path(__file__).resolve().parents[2]

DIALECT = "https://json-schema.org/draft/2020-12/schema"

VALID_SCHEMA = {
    "$schema": DIALECT,
    "type": "object",
    "properties": {
        "name": {
            "type": "string",
        },
    },
    "required": ["name"],
    "additionalProperties": False,
}


@pytest.fixture
def skill(tmp_path):
    path = tmp_path / "content/demo"
    path.mkdir(parents=True)

    (path / "SKILL.md").write_text(
        "---\n"
        "name: demo\n"
        "description: Example skill\n"
        "---\n"
        "# Demo\n",
        encoding="utf-8",
    )

    return path


def write_schema(
    skill,
    content,
    name="profile.schema.json",
):
    path = skill / "schemas" / name
    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(
        json.dumps(content),
        encoding="utf-8",
    )

    return path


def error_codes(result):
    return [issue.code for issue in result.errors]


def test_without_schemas_directory(skill):
    result = SchemaRule().validate(skill)

    assert result.passed
    assert not result.issues


def test_valid_schema(skill):
    write_schema(skill, VALID_SCHEMA)

    result = SchemaRule().validate(skill)

    assert result.passed
    assert not result.issues


def test_multiple_valid_schemas(skill):
    write_schema(
        skill,
        VALID_SCHEMA,
        "first.schema.json",
    )

    write_schema(
        skill,
        VALID_SCHEMA,
        "nested/second.schema.json",
    )

    result = SchemaRule().validate(skill)

    assert result.passed
    assert not result.issues


def test_invalid_schemas_directory(skill):
    (skill / "schemas").touch()

    result = SchemaRule().validate(skill)

    assert error_codes(result) == ["SCH001"]


def test_empty_schemas_directory(skill):
    (skill / "schemas").mkdir()

    result = SchemaRule().validate(skill)

    assert error_codes(result) == ["SCH002"]


def test_ignores_non_schema_json_files(skill):
    write_schema(skill, VALID_SCHEMA)

    (skill / "schemas" / "example.json").write_text(
        "invalid JSON",
        encoding="utf-8",
    )

    result = SchemaRule().validate(skill)

    assert result.passed
    assert not result.issues


def test_invalid_json(skill):
    path = skill / "schemas/profile.schema.json"
    path.parent.mkdir()

    path.write_text(
        '{"type":\n}',
        encoding="utf-8",
    )

    result = SchemaRule().validate(skill)

    assert error_codes(result) == ["SCH003"]
    assert result.errors[0].file == path
    assert result.errors[0].line == 2


@pytest.mark.parametrize(
    ("content", "code"),
    [
        ([], "SCH004"),
        (True, "SCH004"),
        (None, "SCH004"),
        ({}, "SCH005"),
        ({"$schema": None}, "SCH005"),
        ({"$schema": ""}, "SCH005"),
        ({"$schema": "   "}, "SCH005"),
        ({"$schema": 123}, "SCH005"),
        (
            {
                "$schema": "https://example.org/unknown-schema",
            },
            "SCH006",
        ),
        (
            {
                "$schema": DIALECT,
                "type": "invalid-type",
            },
            "SCH007",
        ),
        (
            {
                "$schema": DIALECT,
                "required": "name",
            },
            "SCH007",
        ),
    ],
)
def test_invalid_schema(skill, content, code):
    path = write_schema(skill, content)

    result = SchemaRule().validate(skill)

    assert not result.passed
    assert error_codes(result) == [code]
    assert result.errors[0].file == path


def test_multiple_invalid_schemas(skill):
    first = write_schema(
        skill,
        {},
        "first.schema.json",
    )

    second = write_schema(
        skill,
        {
            "$schema": DIALECT,
            "type": "invalid-type",
        },
        "second.schema.json",
    )

    result = SchemaRule().validate(skill)

    assert not result.passed
    assert error_codes(result) == ["SCH005", "SCH007"]

    assert result.errors[0].file == first
    assert result.errors[1].file == second


def test_runner_skips_schema_rule(skill):
    results = list(
        validate_skill(skill, skill.parents[1])
    )

    assert SchemaRule.name not in [
        result.name for result in results
    ]

    assert all(result.passed for result in results)


def test_runner_includes_schema_rule(skill):
    write_schema(skill, VALID_SCHEMA)

    results = list(
        validate_skill(skill, skill.parents[1])
    )

    schema_results = [
        result
        for result in results
        if result.name == SchemaRule.name
    ]

    assert len(schema_results) == 1
    assert schema_results[0].passed


def test_runner_reports_schema_errors(skill):
    write_schema(skill, {})

    results = list(
        validate_skill(skill, skill.parents[1])
    )

    codes = [
        issue.code
        for result in results
        for issue in result.errors
    ]

    assert codes == ["SCH005"]


def test_niche_benchmark_schema():
    path = ROOT / "content/niche-benchmark"

    result = SchemaRule().validate(path)

    assert result.passed, result.issues
import json
from pathlib import Path

import pytest

from scripts.validator.profiles import validate_profile

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / "tests/fixtures/niche-benchmark"
SCHEMA = ROOT / "content/niche-benchmark/schemas/niche-profile.schema.json"


def fixture(name):
    return json.loads((FIXTURES / f"{name}.json").read_text(encoding="utf-8"))


def check(tmp_path, profile, *, structural_only=False):
    path = tmp_path / "profile.json"
    path.write_text(json.dumps(profile), encoding="utf-8")
    return validate_profile(path, SCHEMA, structural_only=structural_only)


def codes(results):
    return {issue.code for result in results for issue in result.errors}


@pytest.mark.parametrize("name", ["discovery", "benchmark"])
def test_valid_examples(name):
    results = validate_profile(FIXTURES / f"{name}.json", SCHEMA)
    assert len(results) == 2
    assert all(result.passed for result in results), codes(results)


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("unexpected_property", True),
        ("scope", None),
        ("metadata", {"schema_version": "1.0.0"}),
    ],
)
def test_invalid_structure(tmp_path, field, value):
    profile = fixture("discovery")
    profile[field] = value
    results = check(tmp_path, profile)
    assert len(results) == 1
    assert codes(results) == {"PRF003"}


def test_invalid_timestamp(tmp_path):
    profile = fixture("benchmark")
    profile["metadata"]["generated_at"] = "not a date"
    assert codes(check(tmp_path, profile)) == {"PRF003"}


def test_benchmark_requires_selection(tmp_path):
    profile = fixture("benchmark")
    profile["selection"] = fixture("discovery")["selection"]
    assert codes(check(tmp_path, profile)) == {"PRF003"}


def test_wrong_record_type(tmp_path):
    profile = fixture("benchmark")
    profile["selection"]["selected_niche_id"] = "creator_demo"
    assert "SEM002" in codes(check(tmp_path, profile))
    assert not codes(check(tmp_path, profile, structural_only=True))


def test_duplicate_id(tmp_path):
    profile = fixture("benchmark")
    profile["sources"][0]["id"] = "niche_demo"
    assert "SEM001" in codes(check(tmp_path, profile))


def test_cycle(tmp_path):
    profile = fixture("benchmark")
    profile["evidence"][0]["input_evidence_ids"] = ["ev_demo"]
    assert "SEM004" in codes(check(tmp_path, profile))


def test_sample_mismatch(tmp_path):
    profile = fixture("benchmark")
    profile["collection_samples"][0]["platform_format"] = "short"
    assert "SEM008" in codes(check(tmp_path, profile))


def test_coverage_mismatch(tmp_path):
    profile = fixture("benchmark")
    profile["metrics"][0]["coverage"] = 4
    assert "SEM010" in codes(check(tmp_path, profile))


def test_opaque_evidence_values(tmp_path):
    profile = fixture("benchmark")
    profile["evidence"][0]["original_value"] = {"source_ids": ["not-a-reference"]}
    assert not codes(check(tmp_path, profile))


def test_invalid_json(tmp_path):
    path = tmp_path / "profile.json"
    path.write_text('{"test": NaN}', encoding="utf-8")
    assert codes(validate_profile(path, SCHEMA)) == {"PRF001"}

from zipfile import ZipFile

import pytest

from scripts.package_skill import package_skill


def test_package_includes_runtime_contract(tmp_path):
    skill = tmp_path / "content/demo"
    (skill / "schemas").mkdir(parents=True)
    (skill / "references").mkdir()
    (skill / "SKILL.md").write_text("Instructions", encoding="utf-8")
    (skill / "schemas/profile.schema.json").write_text("{}", encoding="utf-8")
    (skill / "references/guide.md").write_text("Guide", encoding="utf-8")
    (skill / "README.md").write_text("Documentation", encoding="utf-8")
    (tmp_path / "LICENSE").write_text("License", encoding="utf-8")

    output = tmp_path / "dist/demo.zip"
    package_skill(tmp_path, skill, output)
    original = output.read_bytes()
    package_skill(tmp_path, skill, output)
    assert output.read_bytes() == original

    with ZipFile(output) as archive:
        assert sorted(archive.namelist()) == [
            "demo/LICENSE",
            "demo/SKILL.md",
            "demo/references/guide.md",
            "demo/schemas/profile.schema.json",
        ]
        assert archive.read("demo/schemas/profile.schema.json") == b"{}"


def test_missing_skill(tmp_path):
    with pytest.raises(ValueError, match="SKILL.md"):
        package_skill(tmp_path, tmp_path / "content/demo", tmp_path / "demo.zip")

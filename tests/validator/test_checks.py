import sys
from pathlib import Path
from subprocess import run
from zipfile import ZipFile

import pytest

from scripts.validator.runner import check_package, discover, validate_skill

ROOT = Path(__file__).resolve().parents[2]
TEXT = "---\nname: demo\ndescription: Exemplo\n---\n# Teste\n"


@pytest.fixture
def skill(tmp_path):
    path = tmp_path / "business/demo"
    path.mkdir(parents=True)
    (path / "SKILL.md").write_text(TEXT)
    return path


def issues(path):
    return [i for r in validate_skill(path, path.parents[1]) for i in r.issues]


def test_minimal(skill):
    assert not issues(skill)


@pytest.mark.parametrize(
    ("content", "code"),
    [
        ("SKILL.md\n" + TEXT, "FMT001"),
        (TEXT.replace("demo", "["), "YML001"),
        ("---\n- item\n---\nBody", "YML002"),
        (TEXT.replace("demo", "bad--name"), "NAM001"),
        (TEXT.replace("demo", "other"), "NAM002"),
        (TEXT.replace("Exemplo", ""), "FMT002"),
        (TEXT.replace("# Teste", ""), "FMT003"),
        (TEXT + "[guia](references/missing.md)", "LNK001"),
        (TEXT + "![imagem](missing.png)", "LNK001"),
        (TEXT + "[fora](../../../outside.md)", "LNK001"),
    ],
)
def test_invalid(skill, content, code):
    (skill / "SKILL.md").write_text(content)
    assert code in [i.code for i in issues(skill)]


def test_discovery(skill):
    (skill / "SKILL.md").unlink()
    root = skill.parents[1]
    (root / "tests/validator").mkdir(parents=True)
    assert discover(root) == [skill]
    assert [i.code for i in issues(skill)] == ["STR002"]


def test_code_examples(skill):
    (skill / "SKILL.md").write_text(
        TEXT + "```\n[ignore](missing.md)\n```\n[site](https://example.org)\n"
    )
    assert not issues(skill)


def test_references(skill):
    (skill / "references").mkdir()
    (skill / "references/a.md").touch()
    assert [i.code for i in issues(skill)] == ["REF002"]
    link = "[guia](./references/a.md)\n"
    (skill / "SKILL.md").write_text(TEXT + link)
    assert not issues(skill)
    (skill / "SKILL.md").write_text(TEXT + link * 2)
    assert [i.code for i in issues(skill)] == ["REF001"]


@pytest.mark.parametrize(
    ("yaml", "code"),
    [
        ("bad: [", "YML001"),
        ("interface: false", "AGT001"),
        ("interface: {display_name: 42}", "AGT002"),
    ],
)
def test_agent(skill, yaml, code):
    (skill / "agents").mkdir()
    (skill / "agents/openai.yaml").write_text(yaml)
    assert [i.code for i in issues(skill)] == [code]


def test_package(tmp_path):
    assert check_package(ROOT).passed
    path = tmp_path / "dist/problem-solving.zip"
    path.parent.mkdir()
    path.write_bytes(b"invalid")
    assert check_package(tmp_path).errors[0].code == "ZIP003"
    with ZipFile(path, "w") as z:
        z.writestr("other", "wrong")
    assert check_package(tmp_path).errors[0].code == "ZIP001"
    src = tmp_path / "business/problem-solving"
    (src / "agents").mkdir(parents=True)
    (src / "SKILL.md").write_bytes(b"a")
    (src / "agents/openai.yaml").touch()
    (tmp_path / "LICENSE").touch()
    with ZipFile(path, "w") as z:
        for name in ["SKILL.md", "agents/openai.yaml", "LICENSE"]:
            z.writestr("problem-solving/" + name, b"b" if name == "SKILL.md" else b"")
    assert check_package(tmp_path).errors[0].code == "ZIP002"


def test_cli(skill):
    cmd = [sys.executable, str(ROOT / "scripts/validate.py"), str(skill)]
    assert run(cmd, check=False).returncode == 0
    (skill / "SKILL.md").unlink()
    assert run(cmd, check=False).returncode == 1

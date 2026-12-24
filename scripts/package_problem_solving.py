"""Gera dist/problem-solving.zip com os arquivos necessários à execução."""

import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "business" / "problem-solving"


def main():
    instructions = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    guides = sorted(re.findall(r"\]\((?:\./)?(references/[\w-]+\.md)\)", instructions))
    available = sorted(
        "references/" + p.name for p in (SKILL / "references").glob("*.md")
    )
    if not guides or guides != available:
        raise ValueError("Confira guias ausentes, duplicados ou sem link no SKILL.md.")

    paths = ["SKILL.md", "agents/openai.yaml", *guides]
    files = {f"problem-solving/{name}": (SKILL / name).read_bytes() for name in paths}
    files["problem-solving/LICENSE"] = (ROOT / "LICENSE").read_bytes()
    output = ROOT / "dist" / "problem-solving.zip"
    output.parent.mkdir(exist_ok=True)
    with ZipFile(output, "w") as archive:
        for name, data in files.items():
            entry = ZipInfo(name)
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
    with ZipFile(output) as archive:
        if archive.testzip() or any(archive.read(k) != v for k, v in files.items()):
            raise ValueError("Falha ao verificar o pacote.")
    print(f"{output.name} gerado com {len(guides)} guias.")


if __name__ == "__main__":
    main()

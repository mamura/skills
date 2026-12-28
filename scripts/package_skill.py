"""Gera um ZIP de instalação para uma skill do repositório."""

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
RUNTIME_DIRS = ("agents", "references", "schemas", "scripts", "assets")


def package_skill(root: Path, skill: Path, output: Path) -> Path:
    root = root.resolve()
    skill = skill.resolve()
    if not skill.is_relative_to(root) or len(skill.relative_to(root).parts) != 2:
        raise ValueError("Esperada uma skill em <categoria>/<nome>")
    if not (skill / "SKILL.md").is_file():
        raise ValueError("SKILL.md ausente")

    paths = [skill / "SKILL.md"]
    for folder in RUNTIME_DIRS:
        directory = skill / folder
        if directory.exists():
            if not directory.is_dir() or directory.is_symlink():
                raise ValueError(f"Diretório inválido: {directory}")
            for path in sorted(directory.rglob("*")):
                if path.is_symlink():
                    raise ValueError(f"Link simbólico não permitido: {path}")
                if path.is_file() and not any(
                    part.startswith(".") or part == "__pycache__"
                    for part in path.relative_to(skill).parts
                ):
                    paths.append(path)

    files = {}
    for path in paths:
        if path.is_symlink() or not path.resolve().is_relative_to(skill):
            raise ValueError(f"Arquivo fora da skill: {path}")
        files[f"{skill.name}/{path.relative_to(skill).as_posix()}"] = path.read_bytes()
    licence = skill / "LICENSE"
    files[f"{skill.name}/LICENSE"] = (
        licence if licence.is_file() else root / "LICENSE"
    ).read_bytes()

    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w") as archive:
        for name, data in sorted(files.items()):
            entry = ZipInfo(name)
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
    with ZipFile(output) as archive:
        if (
            archive.testzip()
            or sorted(archive.namelist()) != sorted(files)
            or any(archive.read(name) != data for name, data in files.items())
        ):
            raise ValueError("Falha ao verificar o pacote")
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", type=Path)
    args = parser.parse_args()
    output = ROOT / "dist" / f"{args.skill.name}.zip"
    try:
        print(package_skill(ROOT, args.skill, output))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

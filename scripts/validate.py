"""Valida as skills do repositório ou uma pasta específica."""

import argparse
from pathlib import Path

from validator.runner import check_package, discover, repository_checks, validate_skill


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", nargs="?", type=Path)
    parser.add_argument(
        "--check-zip",
        action="store_true",
        help="Confere dist/problem-solving.zip com as fontes deste repositório",
    )
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    paths = [args.skill.resolve()] if args.skill else discover(root)
    if not paths:
        parser.error("Nenhuma skill encontrada")
    results = []
    for path in paths:
        print(path.relative_to(root) if path.is_relative_to(root) else path)
        first = len(results)
        results.extend(
            validate_skill(path, root if path.is_relative_to(root) else path)
        )
        for result in results[first:]:
            show(result)
    extra = []
    if not args.skill:
        extra.append(repository_checks(root))
    if args.check_zip:
        extra.append(check_package(root))
    for result in extra:
        show(result)
    results.extend(extra)
    errors = sum(len(r.errors) for r in results)
    warnings = sum(len(r.warnings) for r in results)
    print(
        f"{len(paths)} skill(s), {len(results)} verificações, {errors} erro(s), {warnings} aviso(s)"
    )
    return int(errors > 0)


def show(result):
    print(
        f"  {'ERRO' if result.errors else 'AVISO' if result.warnings else 'OK'} {result.name}"
    )
    for issue in result.issues:
        location = str(issue.file)
        if issue.line:
            location += f":{issue.line}"
        print(f"    {issue.severity} {issue.code} {location} — {issue.message}")


if __name__ == "__main__":
    raise SystemExit(main())

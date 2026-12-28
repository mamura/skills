"""Valida um perfil JSON gerado pela skill niche-benchmark."""

import argparse
from pathlib import Path

from validate import show
from validator.profiles import validate_profile

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "content/niche-benchmark/schemas/niche-profile.schema.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    parser.add_argument(
        "--structural-only",
        action="store_true",
        help="Executa apenas a validação contra o JSON Schema",
    )
    args = parser.parse_args()
    results = validate_profile(
        args.profile, SCHEMA, structural_only=args.structural_only
    )
    for result in results:
        show(result)
    errors = sum(len(result.errors) for result in results)
    print(f"{len(results)} verificações, {errors} erro(s)")
    return int(errors > 0)


if __name__ == "__main__":
    raise SystemExit(main())

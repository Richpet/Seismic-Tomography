from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    required = [
        "archive",
        "config",
        "docs",
        "results",
        "scripts",
        "src/seistomo",
    ]

    missing = [item for item in required if not (ROOT / item).exists()]
    if missing:
        print("Missing required paths:")
        for item in missing:
            print(f"  - {item}")
        return 1

    print("Repository layout looks good.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

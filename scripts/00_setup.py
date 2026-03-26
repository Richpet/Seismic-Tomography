from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    required_dirs = [
        ROOT / "archive",
        ROOT / "archive" / "metadata",
        ROOT / "archive" / "continuous",
        ROOT / "archive" / "events",
        ROOT / "config",
        ROOT / "docs",
        ROOT / "results",
        ROOT / "scripts",
        ROOT / "src" / "seistomo",
    ]

    for path in required_dirs:
        path.mkdir(parents=True, exist_ok=True)

    init_file = ROOT / "src" / "seistomo" / "__init__.py"
    init_file.touch(exist_ok=True)

    print("Project layout checked and initialized.")


if __name__ == "__main__":
    main()


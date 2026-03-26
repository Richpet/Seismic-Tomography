from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "earthquake_tomography.yaml"


def main() -> None:
    print(f"Earthquake tomography workflow placeholder using config: {CONFIG}")
    print("Implement catalog filtering, picking, travel-time assembly, and inversion stages here.")


if __name__ == "__main__":
    main()

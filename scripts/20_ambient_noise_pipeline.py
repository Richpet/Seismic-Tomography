from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "ambient_noise.yaml"


def main() -> None:
    print(f"Ambient-noise workflow placeholder using config: {CONFIG}")
    print("Implement preprocessing, correlation, dispersion measurement, and inversion stages here.")


if __name__ == "__main__":
    main()

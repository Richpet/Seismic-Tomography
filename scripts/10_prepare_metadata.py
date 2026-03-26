from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
METADATA_DIR = ROOT / "archive" / "metadata"


def main() -> None:
    stationxml_files = sorted(METADATA_DIR.glob("*.xml"))
    print(f"Found {len(stationxml_files)} metadata file(s) in {METADATA_DIR}.")
    print("Next step: add StationXML parsing and QC checks here.")


if __name__ == "__main__":
    main()

from pathlib import Path

ENTRY = "The backup passed every night for a year; when we finally restored it, it contained 365 copies of the same empty folder."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_dir.joinpath("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

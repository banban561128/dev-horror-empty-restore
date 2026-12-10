"""The Empty Restore — a make.fun competition entry.

Writes a one-sentence developer horror story to /output/entry.txt.
The story must be 1-200 characters, matching the competition gate.
"""

from pathlib import Path

ENTRY = "The backup passed every night for a year; when we finally restored it, it contained 365 copies of the same empty folder."

# Competition gate: entry.txt must hold 1-200 characters of non-blank text.
assert 1 <= len(ENTRY) <= 200, f"ENTRY must be 1-200 characters, got {len(ENTRY)}"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_dir.joinpath("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

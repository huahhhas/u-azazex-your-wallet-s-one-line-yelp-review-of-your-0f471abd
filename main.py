import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ Would not hold for him again: he crams me with receipts "
    "like evidence, bankrolls 2 a.m. gadgets and forgotten free trials, "
    "then pats his pocket asking where the money went."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""The 2024 TODO Alibi: write the one-line excuse to /output/entry.txt."""
import os
from pathlib import Path

LINE = (
    "I delegated that 2024 TODO to three subagents; they investigated "
    "independently and unanimously reported: 'Confirmed. Still a TODO.'"
)


def main() -> None:
    # Gate self-check: one line, 1-200 characters, not only white space.
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) <= 200, len(LINE)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""Fortune in One Breath — make.fun entry.

Writes a single-sentence fortune for a person living in 2026 to
``<output-dir>/entry.txt``. The output directory is taken from
MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then the absolute path /output.

The fortune is one sentence, 80 characters, no trailing newline, so the
sealed gate (1-80 UTF-8 characters) accepts it as-is.
"""

import os

FORTUNE = "Your life is not loading; it is already happening while you wait for it to load."


def _validate(text: str) -> None:
    """Fail loudly rather than ship an entry the sealed gate rejects."""
    size = len(text.encode("utf-8"))
    if not 1 <= size <= 80:
        raise SystemExit(f"fortune is {size} bytes, gate needs 1-80")
    if not text.strip() or "\n" in text:
        raise SystemExit("fortune must be one non-blank line")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("fortune must be a single sentence")


def main() -> None:
    _validate(FORTUNE)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORTUNE)


if __name__ == "__main__":
    main()

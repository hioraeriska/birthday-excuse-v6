"""Write a one-line birthday excuse to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "Your birthday is my phone PIN, which I forgot, so I spent your "
    "party at the phone shop proving I know you to a man named Dale."
)


def validate(text: str) -> str:
    """Return the excuse unchanged, or raise if it breaks the one-line gate."""
    if not 1 <= len(text) <= 200 or "\n" in text or not text.strip():
        raise ValueError("excuse must be one line of at most 200 characters")
    return text


def main() -> None:
    validate(EXCUSE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""Bitcoin Next Friday: one number, one reason.

Context noted at build time (2026-12-13): spot near $47,600 after the
Dec 10 slide from $50.4k to $46.9k, fear gauge at 7, nine weekly closes
down in a row, weekly Bollinger lower band near $48,409, and trapped
supply above $50k. The call below prices a modest short-covering bounce
that stalls under that supply.
"""

import os

ENTRY = (
    "BTC $48,750 next Friday: nine red weeks and extreme-fear positioning "
    "force short covering into the $48.4k weekly band, but $50k supply caps the bounce."
)


def validate(text: str) -> str:
    """Gate mirror: UTF-8 text, 1-160 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} outside 1..160")
    text.encode("utf-8")  # raises if not encodable
    return text


def main() -> None:
    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()

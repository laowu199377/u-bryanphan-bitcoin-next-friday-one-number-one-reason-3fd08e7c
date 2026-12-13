"""One BTC number for next Friday, with the single reason behind it.

My read of the tape: nine weekly closes down in a row and a fear gauge
in single digits leave shorts crowded. Covering should lift price back
toward the weekly band near $48.4k, but the supply trapped above $50k
keeps a lid on the bounce, so I am not chasing a breakout.
"""

from pathlib import Path

# The whole entry: exact price first, then why.
PREDICTION = (
    "BTC $48,750 next Friday: nine red weeks and extreme-fear positioning "
    "force short covering into the $48.4k weekly band, but $50k supply caps the bounce."
)

OUTPUT_FILE = Path("/output/entry.txt")


def check_entry(text: str) -> str:
    """Mirror the competition gate: UTF-8, 1-160 chars, not blank."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    text.encode("utf-8")  # fail early if it cannot be written as UTF-8
    return text


def main():
    line = check_entry(PREDICTION)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Apakah semua air sama? — one-line answer in Indonesian.

Competition: u-coral-stork-91-apakah-semua-air-sama-09b3382a
("Apakah semua air sama?" — Is all water the same?)

The line answers "no" with a reason: well water and tears are both
water, but they cramp different things — the stomach versus the heart.
The wordplay on "mules" (stomach cramps / heartache) carries the joke.

Writes the single line to /output/entry.txt.
"""

SETUP = "Tidak: air sumur bikin perut mules, air mata bikin hati mules"
PUNCHLINE = " — sama-sama H₂O, beda yang mules."


def build_line() -> str:
    """Join the setup and the punchline into the entry line."""
    return SETUP + PUNCHLINE


def validate(line: str) -> None:
    """Assert the entry is a single valid line of 1-140 characters."""
    assert isinstance(line, str)
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, must be 1-140"


def main() -> None:
    line = build_line()
    validate(line)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

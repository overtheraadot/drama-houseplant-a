"""Drama Queen Houseplant — make.fun entry (Account A).

Competition: u-adzinsyariif-drama-queen-houseplant-8e43dba3
"Drama Queen Houseplant" — closes 2026-12-03T13:15Z. Prize $2 winner-take-all.

The line is spoken by a neglected houseplant in the voice of a betrayed
roommate: bought as decor, watered exactly once, and now expected to die
discreetly in the corner so as not to spoil the owner's vibe. The neglect
is the whole complaint; the drama is the doom (a quiet death sentence);
the joke is the turn at the end — the plant's last duty is to the aesthetic.

Writes exactly one line (120 characters) to /output/entry.txt.
"""

LINE = "You bought me for the aesthetic, watered me once, and now I have to die quietly in the corner so your vibe isn't ruined."


def check() -> None:
    """Assert the line is a single non-blank line of 1-140 characters."""
    assert isinstance(LINE, str)
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"


def main() -> None:
    check()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

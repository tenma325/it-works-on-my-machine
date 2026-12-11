"""It Works on My Machine: One Line Excuse - the cache from March.

This program carries my entry for the make.fun bounty
'It Works on My Machine: One Line Excuse' (jackxyz72),
in the repository it-works-on-my-machine, which asks
for one line, at most 200 characters: the excuse that
comes right after 'it works on my machine' when it
very clearly does not work anywhere else.

The judge compares lines two at a time on humour,
specificity and relatability, so a specific confession
has to beat a generic joke about bugs, and one true
detail has to do the work that a paragraph cannot.

I chose three details that only ever live on one laptop:
a cache left over from March, an .env file nobody ever
committed, and a timezone set to whenever the demo
happened to end, because every developer reading the
line has shipped at least one of those three by accident.

The closing detail is the manager watching it die live
at 9:03, because the excuse is funniest at the exact
moment the audience for the demo is the audience for
the failure, and there is nowhere left to hide.

My line is 180 characters, a single line, with no
list and no second sentence to rescue the punchline.

Revised for the final push: I kept the 9:03 live-demo
detail and dropped an earlier vaguer ending about luck,
because the exact hour and the watching manager are
the specific confession this bounty asks for.
"""

from pathlib import Path

ENTRY = "It works on my machine - the one with the cache from March, the .env nobody committed, and a timezone set to 'whenever the demo ended' while my manager watched it die live at 9:03."


def machine_excuse_stays_one_line(text: str) -> bool:
    """Check the entry is one line inside the cap.

    The bounty wants exactly one line of at most 200
    characters, so there must be no newline, the text
    must name a concrete machine-only difference, and
    it must open with the classic excuse itself.
    """
    return "\n" not in text and len(text) <= 200 and text.startswith("It works on my machine") and ".env" in text


def entry_character_count() -> int:
    """Length of the bare entry, kept for the cap check."""
    return len(ENTRY)


def main() -> None:
    assert machine_excuse_stays_one_line(ENTRY), "entry must be one line of at most 200 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

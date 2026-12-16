"""One excuse for hitting snooze, at most 120 characters.

Drafts:
 - The alarm works for me now; I promoted it to a suggestion.
 - Five more minutes: my dreams just reached the part where I
   explain this to my boss.
 - I am not late, I am buffering at 6:47 AM.
 - My bed and I are in a committed relationship and mornings
   are the other woman.
 - Snooze is just my alarm asking twice because it knows
   I am worth it.

Winner: the dream promotion, because nine minutes is exactly
what a snooze buys and she earned it.
"""

from pathlib import Path as P

EXCUSE = (
    "I hit snooze because my dream self just got promoted, "
    "and she deserves to enjoy it for nine more minutes."
)

assert len(EXCUSE) <= 120
assert "\n" not in EXCUSE, "exactly one line of text"


def go() -> None:
    dest = P("/output/entry.txt")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    go()

"""One Line: The Moon's Review of Earth (max 140 chars, English).

Selection notes. Candidates considered and why they lost:
- A tides-and-moods line alone felt like the first joke everyone writes.
- A comment-sections line was funny but the Moon would not know the term.
- A flags-and-footprints line read like a trivia card, not a review.
- A lit-night-sky line was pretty, yet generic poetry in disguise.
- A rover line confused Mars hardware with lunar visitors.
Winner: the Moon as an unpaid worker tipped in flags and golf balls.
It is concrete (tides, six flags, two golf balls), quietly bitter,
and the final clause turns a complaint into a review verdict.
The golf balls are real: Apollo astronauts left two on the surface.
Four billion years sets the timescale only the Moon can claim.
Every word either sets the scene or sharpens the ingratitude.
"""

import os

LINE = (
    "Four billion years pulling their tides for free, and my tip was "
    "six flags, two golf balls, and being blamed for their moods."
)


def main() -> None:
    # Gate: one English line, 1-140 characters, no links or lists.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "http" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

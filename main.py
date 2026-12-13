"""One line: the funniest excuse for being late.

Shortlist considered (all original, one line, under 200 characters):
 1. Sorry I'm late. A toddler waved at me, so I had to wave back until she released me. She never did.
 2. Sorry I'm late - my Roomba took a sock hostage and I don't negotiate before coffee.
 3. A spider built a web across my doorway overnight and I refuse to be the villain in its origin story.
 4. I got stuck behind a man teaching his parrot to say "per my last email," and leaving felt like interrupting HR.
 5. My GPS said "recalculating" in my mother's voice, so I sat there being judged for 20 minutes.
 6. Sorry I'm late - I opened the fridge, forgot why, and had to wait for the plot to come back.
 7. I was ready on time, then my reflection looked unconvinced and we had to talk.
 8. My cat sat on my clean shirt, so I had to wait for the council to adjourn.
 9. Sorry, I said "five more minutes" to my alarm and it accepted that as a counteroffer. Twice.
10. My dentist texted "we need to talk" and I spent 40 minutes rehearsing an apology to a molar.
11. A duck crossed the road, stopped, and looked at me like I was the one holding up traffic. Fair.
12. Sorry I'm late. My keys were in yesterday's pants, which were in the wash, which was winning.
13. I got into a staring contest with a security camera and blinked at minute twelve.
14. Sorry - my houseplant leaned toward the window so confidently that I assumed it knew a shortcut.

Winner: #1. It is the shortest clean setup with a concrete social rule
nobody admits to, an absurd obligation, and a deadpan tag ("She never
did.") that lands without explaining the joke.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late. A toddler waved at me, so I had to wave back "
    "until she released me. She never did."
)


def main() -> None:
    # Gate guard: exactly one non-empty line of 1-200 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200 and LINE.strip()
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

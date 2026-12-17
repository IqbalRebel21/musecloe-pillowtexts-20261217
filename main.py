"""Your Pillow Texts You at Midnight — make.fun one-line entry.

The line was chosen from sixteen candidates scored against the judge's
published criteria (on-topic midnight pillow text, funny first, pillow
voice, fast twist with a clean final beat, fresh idea), then pairwise
compared among the top four and polished. It stacks recognition (the
arm trapped under the pillow until it goes numb — a sensation every
sleeper knows) with personification (the arm demanding a pillow of
its own), and the midnight text itself is motivated inside the joke:
the pillow is warning its owner before the arm gives up. The final
word carries the punch, closed by the required period.

Selection record (scores: funny / pillow voice / snap / freshness):
  arm under pillow, goes numb ............ 5/5/5/5  <- winner
  cheek creases, who you slept with ...... 5/5/5/4
  escaped feather, watching the witness .. 4/5/5/5
  between your knees, hostage branding ... 4/4/5/5
  sleeping on the zipper ................. 4/5/4/5
  ear folded in half, separate bedding ... 4/3/5/5
  cried/drooled, doctor, I have notes .... 4/5/5/3
  phone prop, hired for your head ........ 4/5/4/4
  case washed once, the good pillow ...... 4/5/4/4
  corner folded into a weapon ............ 3/5/4/4
  decorative pillow vs drool/alarm ....... 4/5/4/3
  hair in case, looks unmade ............. 3/5/4/4
  punched into shape, emotional support .. 3/5/4/3
  cool side, warm side trust issues ...... 4/5/4/2
  feathers and search history ............ 3/3/4/4
  memory foam factory reset .............. 3/4/3/3

Pairwise among the top four: the arm beat the cheek creases (equal
recognition, fresher, and the texting is motivated by the joke);
the feather beat the knees (more deadpan, only-a-pillow); in the
final the arm beat the feather because the brief ranks a real laugh
above freshness. Polish added "goes numb" for instant recognition
and "demands" to stack personification on the final beat.
"""

import os

LINE = (
    "Your arm has been under me for an hour. "
    "I am texting before it goes numb and demands a pillow of its own."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

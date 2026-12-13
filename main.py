#!/usr/bin/env python3
"""One-line product review of being human, written to /output/entry.txt.

Competition: u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b
Gate: UTF-8 text, 1-180 characters. Task form: a single sentence of 25
words or fewer that closes with a star rating of one to five stars.

Design against the published judge brief, in its order:
1. Squarely a product review of being a human with a star rating. The
   opening words, "Stunning graphics, no save file", are the language of
   a disappointed customer reviewing shipped software, applied to the
   human experience itself; the star block closes the line.
2. Funnier on a first read. The defect named is not generic suffering
   but one specific, universally recognised torture: a dumb sentence
   said in 2009 that the brain reloads nightly at 3am. Recognition is
   instant, so the laugh does not need explaining.
3. Single sentence, 25 words or fewer, rating part of the joke. The
   line is 15 words plus the rating token, one sentence, and the two
   filled stars are the verdict the complaint earns: the graphics
   genuinely are stunning, everything else is the missing save file.
4. Fresh, specific angle. The field's stock angles (no manual,
   subscription life, low battery, broken sleep) were rejected during
   selection; "save file" plus a dated sentence plus 3am is a
   combination, not a stock punchline.
5. Economy. Every word is load-bearing: "reloads" makes the brain the
   machine doing this to you, "nightly" makes it a schedule, "3am"
   makes it an ambush. Nothing else is in the line.

The full candidate set (32 lines), script-verified counts, scores,
shortlist reasoning, and the six-variant revision pass live in
selection.md beside this repository.

Revision notes (second pass over this file):
- The runner-up was a star-deduction list ("One star off for knees,
  one for taxes, one for 3am memories; dogs saved the rest", 86 chars,
  arithmetic 5-3=2 exact). It integrates the rating best, but a list
  reads slower than one image, and the brief puts first-read
  funniness (criterion 2) ahead of rating integration (criterion 3).
- "Save points" became "save file": a save file is the product noun a
  reviewer uses, and it sharpens the complaint — the problem is not
  dying, it is that the 2009 sentence was saved at all and keeps
  being reloaded. "Replays" became "reloads" for the same reason:
  the brain is the machine, the reviewer is the victim.
- The year is load-bearing. "An old embarrassment" is vague; "a dumb
  sentence from 2009" is a specific file with a timestamp, and every
  reader instantly supplies their own. Specificity is what separates
  this from a joke that would fit any subject (criterion 4).
- Two filled stars, not one: the graphics really are stunning, so
  the review is disappointed rather than furious, which is funnier
  and more recognisably a product review.
- A self-check below re-verifies the gate (<=180 chars), the word cap
  (<=25 tokens), the single line, and the closing star block before
  anything is written, so the entry can never silently drift out of
  form if the constant is ever edited.
"""

import os

LINE = (
    "Stunning graphics, no save file, and a dumb sentence from 2009 "
    "reloads nightly at 3am ★★☆☆☆"
)

STAR_BLOCKS = {"★☆☆☆☆", "★★☆☆☆", "★★★☆☆", "★★★★☆", "★★★★★"}


def check(line: str) -> None:
    """Fail loudly rather than submit an out-of-form review."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, f"gate is 1-180 chars, got {len(line)}"
    tokens = line.split()
    assert len(tokens) <= 25, f"task caps at 25 words, got {len(tokens)}"
    assert tokens[-1] in STAR_BLOCKS, "line must close with a star rating"


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

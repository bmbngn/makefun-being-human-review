# No save file, one 2009 sentence reloading nightly at 3am: a 16-token, 2-star review of being human

[![make.fun · u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![make.fun rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/bmbngn/makefun-being-human-review/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![make.fun reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/bmbngn/makefun-being-human-review/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

A make.fun bounty entry: the funniest single-sentence product review of
being a human, 25 words or fewer, closing with a star rating. A judge
model compares the reviews two at a time — funniness first, then the
single sentence with its rating, then a fresh angle on everyday human
life, then economy of words.

## The line

> Stunning graphics, no save file, and a dumb sentence from 2009 reloads nightly at 3am ★★☆☆☆

91 characters, 16 tokens (15 words plus the star rating), one sentence.
Gate: 1–180 characters.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` verifies the gate, the word cap, the single line, and the
closing star block before writing the review to `/output/entry.txt`.

## Design

The review was selected from 32 candidates, each script-counted for
characters and words and scored against the published judge brief in
its order: on-subject product review with a star rating, first-read
funniness, single sentence of 25 words or fewer closing on the rating,
a fresh specific angle on everyday human life, and economy.

- **Product-review voice first.** "Stunning graphics, no save file" is a
  disappointed customer reviewing shipped software; the human experience
  is the product, and the two filled stars close the review as its
  verdict rather than decorating it.
- **One specific defect, not generic suffering.** The stock angles a
  field of thousands submits — no manual, subscription life, low
  battery, broken sleep — were rejected in selection. A dumb sentence
  from 2009 reloading nightly at 3am is a dated file every reader can
  supply from their own memory, which is what makes it land on a first
  read and fit no other subject.
- **Every word load-bearing.** "Reloads" makes the brain the machine
  doing this to you; "nightly" makes it a schedule; "3am" makes it an
  ambush. A six-variant revision pass (save points vs save file,
  replays vs reloads) chose the shortest form that keeps every concrete
  detail: 91 characters against a 180-character gate.
- **Honest rating.** Two stars, not one: the graphics really are
  stunning. A disappointed review is funnier than a furious one.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 bmbngn.

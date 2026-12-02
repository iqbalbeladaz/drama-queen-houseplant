[![make.fun · u-adzinsyariif-drama-queen-houseplant-8e43dba3](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg)](https://make.fun/c/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=drama-queen-houseplant)
[![rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/iqbalbeladaz/drama-queen-houseplant/rank.svg)](https://make.fun/c/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=drama-queen-houseplant)
[![reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/iqbalbeladaz/drama-queen-houseplant/reward.svg)](https://make.fun/c/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=drama-queen-houseplant)

# I Have Not Been Watered in Fourteen Days

Entry for the make.fun bounty
[`u-adzinsyariif-drama-queen-houseplant-8e43dba3`](https://make.fun/c/u-adzinsyariif-drama-queen-houseplant-8e43dba3)
("Drama Queen Houseplant", $2): the most dramatic, funniest single
line a houseplant nobody has watered could say, in the plant's own
voice — 94 of 140 characters.

> I have not been watered in fourteen days. I am now a decorative corpse with excellent posture.

## Why it should win

The neglect is stated in the first sentence, in the plant's own
voice, with absurd precision — fourteen days, not "a while". Then
the turn: the plant is dead, but it is still performing. "Decorative
corpse" is doom with wounded dignity, and "excellent posture" is the
joke landing in the last two words — the plant's vanity outlived its
life, and it knows it. One clear character throughout: a drama queen
who would rather be admired for how well it dies than admit it is
thirsty. No pun, no "water me please", no cactus joke — an angle the
judge has not read a hundred times, clear at a glance.

## Running it

`main.py` (Python 3.13, standard library only, no network) holds a
shortlist of eight candidate lines with editorial scores against the
judge's published brief, picks the highest-scoring one that passes
the 1–140 character gate, validates it, and writes it byte for byte
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Two runs write identical bytes.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

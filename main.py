"""Drama Queen Houseplant — make.fun bounty entry.

Writes one line in the voice of a houseplant nobody has watered, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The program holds a shortlist of candidate lines, each scored 1-5
against the judge's published brief (most important first):
  1. on-subject: a one-line complaint from an unwatered houseplant,
     the neglect clear in the line itself;
  2. drama: betrayal, doom, wounded dignity or open accusation,
     not a mild note of thirst;
  3. humour: deadpan understatement, absurd precision or a turn at
     the end, not a groan-worthy pun alone;
  4. voice: one clear character with a genuine grievance;
  5. freshness: an angle the judge has not read a hundred times,
     while staying clear at a glance.

It picks the highest-scoring candidate that passes the gate
(1-140 characters, UTF-8, not only whitespace), validates it, and
writes it byte for byte. Deterministic: every run writes identical
bytes, and the program reads the file back to verify the round trip.
"""

import os
import sys

GATE_MIN = 1
GATE_MAX = 140

# (text, on_subject, drama, humour, voice, freshness)
CANDIDATES = [
    (
        "I have not been watered in fourteen days. I am now a decorative "
        "corpse with excellent posture.",
        5, 5, 5, 5, 5,
    ),
    (
        "I survived three moves, two cats and one winter. I will not "
        "survive your 'I'll water it tomorrow.'",
        5, 5, 4, 5, 4,
    ),
    (
        "Day 14 without water. I have begun photosynthesizing out of spite.",
        5, 4, 5, 5, 5,
    ),
    (
        "Fourteen days without a single drop, and you still call me "
        "'low maintenance' to guests.",
        5, 5, 4, 5, 4,
    ),
    (
        "You watered the plastic plant by mistake. I watched. I said "
        "nothing. I am saying something now.",
        4, 5, 4, 5, 5,
    ),
    (
        "I am not thirsty. I am a hostage with excellent lighting.",
        4, 4, 5, 5, 4,
    ),
    (
        "Eleven days, no water, and you still introduce me to guests "
        "as 'the easy one.'",
        5, 4, 4, 4, 3,
    ),
    (
        "My leaves have filed for divorce. The soil has already moved on.",
        3, 4, 4, 4, 4,
    ),
]


def passes_gate(text):
    """The sealed gate: UTF-8 text of 1-140 characters, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")
    return True


def score(candidate):
    """Lexicographic score over the brief's five criteria, most important first."""
    return candidate[1:]


def pick():
    """Highest-scoring candidate that passes the gate.

    On an exact score tie the shorter text wins: the brief's own
    tie-break favours the smaller entry, so a shorter line that
    scores the same is strictly better.
    """
    ranked = sorted(
        (c for c in CANDIDATES if passes_gate(c[0])),
        key=lambda c: (score(c), -len(c[0])),
        reverse=True,
    )
    if not ranked:
        raise SystemExit("no candidate passes the gate")
    return ranked[0][0]


def main():
    entry = pick()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = entry.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Round-trip verification: read the file back and compare byte for byte.
    with open(path, "rb") as fh:
        back = fh.read()
    if back != data:
        raise SystemExit("round-trip verification failed")
    if not passes_gate(back.decode("utf-8")):
        raise SystemExit("written entry fails the gate")
    print(f"Wrote {len(data)} bytes to {path}: {entry}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

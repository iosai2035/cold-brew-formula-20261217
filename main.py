#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one repeatable concentrate recipe (1-180 chars) to
/output/entry.txt, falling back to ./output/entry.txt when /output
is not writable.

Craft notes (why these exact numbers):
- Ratio 1:5 by weight (100g coffee : 500g water) sits in the classic
  concentrate zone: strong enough to dilute 1:1, clean scale-friendly
  numbers a beginner can repeat. A 1:4 batch is stronger but tips
  bitter more easily and needs fussier dilution math.
- Grind cue "coarse, raw-sugar grind": fine grounds over-extract,
  turn bitter, and clog the filter; raw sugar is a visual target
  anyone can match without a grinder dial.
- Steep 16h in the fridge: room-temperature steeps vary with the
  kitchen, and past ~24h the cup goes woody. A fridge hold is the
  most repeatable middle ground.
- Anti-bitterness secret: paper-filter and never squeeze the grounds.
  Squeezing pushes bitter fine particles through the filter; letting
  it drip keeps the concentrate sweet and clean. (A pinch of salt only
  masks bitterness; not squeezing prevents it.)
- Stir once up front so every ground is wet; dry pockets under-extract.

Alternatives weighed pairwise and rejected:
- 1:4 (125g : 500g, dilute 1:2): more concentrate per jar, but the
  extra strength extracts harsher compounds and the 1:2 dilution is
  easier for a beginner to misjudge than an even 1:1.
- 12h at room temperature: faster, but kitchen temperature varies by
  season and home, so the same recipe extracts differently each time;
  the fridge pins the temperature and the result.
- A pinch of salt as the secret: it only masks perceived bitterness
  after the fact, while not squeezing stops bitter fines from ever
  reaching the cup — prevention beats masking.
"""

import os
import sys

LINE = (
    "100g coffee (coarse, raw-sugar grind) + 500g cold water (1:5). "
    "Stir, cover, steep 16h in fridge. Paper-filter; never squeeze "
    "grounds. Dilute 1:1 with cold water or milk."
)


MAX_CHARS = 180


def write_entry(line: str) -> str:
    """Write the line plus a newline; return the path used."""
    line.encode("utf-8")  # contract is UTF-8; fail loudly if not encodable
    if not 1 <= len(line) <= MAX_CHARS or "\n" in line or "\r" in line:
        raise ValueError("entry must be one line of 1-180 chars")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            return target
        except OSError:
            continue
    raise OSError("could not write entry to /output or ./output")


def main() -> int:
    write_entry(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

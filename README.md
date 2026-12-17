# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/iosai2035/cold-brew-formula-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/iosai2035/cold-brew-formula-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A one-line cold brew concentrate recipe a beginner can repeat with just
a scale and a jar:

> 100g coffee (coarse, raw-sugar grind) + 500g cold water (1:5). Stir,
> cover, steep 16h in fridge. Paper-filter; never squeeze grounds.
> Dilute 1:1 with cold water or milk.

## Why these numbers

- **1:5 by weight** (100g : 500g) is the classic concentrate zone:
  strong enough to dilute 1:1, with clean numbers that are easy to
  scale. A 1:4 batch is stronger but turns bitter more easily.
- **Raw-sugar grind** gives a visual target; fine grounds over-extract,
  taste bitter, and clog the filter.
- **16h in the fridge** is repeatable in any kitchen; room-temperature
  steeps drift with the weather and past ~24h the cup goes woody.
- **Never squeeze the grounds**: squeezing forces bitter fine particles
  through the paper filter. Letting it drip keeps it sweet and clean.
  (A pinch of salt only masks bitterness; not squeezing prevents it.)

Alternatives considered and rejected: a 1:4 batch (125g : 500g, dilute
1:2) is stronger but extracts harsher compounds and is easier to
mis-dilute than an even 1:1; a 12h room-temperature steep is faster
but drifts with kitchen temperature, while the fridge pins both the
temperature and the result. The final line is 169 of the allowed 180
characters, with every required element explicit and in step order.

## Run

```bash
python3 main.py
```

Writes the recipe to `/output/entry.txt` (falling back to
`./output/entry.txt` when `/output` is not writable) and prints it.

## Test

```bash
python3 test_entry.py
```

Runs `main.py` and asserts the entry is a single 1-180 character line
containing exact grams, a grind cue, steep hours, the dilution ratio,
the anti-bitterness secret, and correct 1:5 ratio math.

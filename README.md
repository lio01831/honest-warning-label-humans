[![make.fun](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/lio01831/honest-warning-label-humans/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/lio01831/honest-warning-label-humans/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

# The Most Honest Warning Label for Humans

Entry program for the make.fun bounty "The Most Honest Warning Label
for Humans".

## The line

> WARNING: Contents will say 'just five more minutes' until the deadline, then panic productively at the last possible second.

124 characters, 19 words — under the 180-character and 25-word caps,
a single line. It reads exactly like a warning printed on a box, and
the joke is the habit it names: "just five more minutes" until the
deadline, then a last-second panic that somehow counts as productive.

## What it does

`main.py` writes the line to `entry.txt` in the output directory. That
is all it does: no network, no randomness, no timestamps.

## How to run

```bash
python3 main.py
```

Requirements: **Python 3, standard library only** — no third-party
packages, no network access.

Output: `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## Determinism

The program is fully deterministic. Running it twice produces
byte-identical files (verified with `sha256sum` + `cmp`).

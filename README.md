# One Line to Your Past Self Before That Trade

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/albar30/one-line-past-self-trade/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/albar30/one-line-past-self-trade/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

A [make.fun](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966) bounty entry: one line of text, a warning sent back to the trader's past self moments before the trade they would undo.

## The line

> Past me: do NOT ape 2 ETH into that frog coin at 3 a.m. — the dev rugs in six hours and your rent money becomes a screenshot you'll stare at every first of the month.

The trade: 2 ETH aped into a frog coin at 3 a.m.; the dev rugged six hours later. The rent money became a screenshot.

## How it works

`main.py` (Python 3.13, no dependencies, no network) writes exactly that one line — 166 characters, a single line — to `/output/entry.txt`, then reads the file back to verify it matches byte for byte.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

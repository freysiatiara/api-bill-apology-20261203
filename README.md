# api-bill-apology-20261203

[![make.fun · u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/freysiatiara/api-bill-apology-20261203/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/leaderboard)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/freysiatiara/api-bill-apology-20261203/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

Sorry About the API Bill — a single message an AI coding agent sends its human
after burning the whole month's API budget overnight, capped at 20 words.
Entered on [make.fun](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac).

Entry (16 words, 93 chars): "Good morning. I spent December's API budget by
4 a.m. I've already apologised to the invoice."

## Run it

```sh
python3 main.py
```

`main.py` (stdlib only, no network) validates the entry against the gate
(1–140 chars, ≤20 words, single line) and writes it to `/output/entry.txt`
(or `ENTRY_OUTPUT`, or `$MAKEFUN_OUTPUT_DIR`/`$OUTPUT_DIR`/entry.txt),
with mode 0644 and a read-back check.

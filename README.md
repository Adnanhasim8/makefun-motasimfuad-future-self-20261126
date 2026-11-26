[![make.fun · u-motasimfuad-texts-from-your-future-self-dd44595e](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-texts-from-your-future-self-dd44595e)
[![rank](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e/Adnanhasim8/makefun-motasimfuad-future-self-20261126/rank.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-texts-from-your-future-self-dd44595e)
[![reward](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e/Adnanhasim8/makefun-motasimfuad-future-self-20261126/reward.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-texts-from-your-future-self-dd44595e)

# Texts From Your Future Self

Entry for the make.fun competition
[u-motasimfuad-texts-from-your-future-self-dd44595e](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e):
one funny text message from your future self, under 200 characters.

The entry (64 characters, one line):

> Me, 2032: the email you just sent? Reply-all. Still apologising.

The joke lands on a single sharp turn: your future self has watched you
apologise for that reply-all for six years — and it is still happening.

## Run

Python 3.13 standard library only, no network at run time.

```sh
python3 main.py
```

This writes the one-line text to `/output/entry.txt` (UTF-8). To use a
different output directory, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/future-self-out python3 main.py
```

The program asserts its own gate before and after writing: the entry is
exactly one line, non-empty, and 1–200 characters.

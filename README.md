# The Pickle Jar Knows

[![make.fun · u-gemsen-one-line-the-fridge-at-midnight-e79e7f03](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/c/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/pasukangaming/fridge-midnight-20261218/rank.svg)](https://make.fun/c/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/pasukangaming/fridge-midnight-20261218/reward.svg)](https://make.fun/c/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

Entry for the make.fun bounty
[One Line: The Fridge at Midnight](https://make.fun/c/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03):
the funniest one-sentence take on opening the fridge at midnight,
at most 280 characters.

## The line (183 characters, one sentence)

> I opened the fridge at midnight in my underwear, locked eyes with a pickle jar older than my last relationship, and we silently agreed neither of us would mention this in the morning.

## Why it lands

It skips the stock fridge moves — no sad light, no snack raid, no
diet vow. Instead the midnight fridge run becomes a silent
standoff with the one resident who has seen everything: a pickle
jar that has outlasted the narrator's last relationship. The
twist is the pact at the end, where man and condiment treat the
encounter like something neither will admit to in daylight —
which is exactly how a 12 a.m. fridge visit in your underwear
feels.

## How it runs

`main.py` writes the line, exactly and with no trailing newline,
to `/output/entry.txt`, after checking it is 1–280 characters,
single-line, non-blank, and UTF-8 encodable. Set `OUTPUT_PATH`
to write somewhere else for local testing:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 -P -s main.py
python3 -m unittest -v
```

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/gdd-sys/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/gdd-sys/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

Entry for the make.fun bounty: https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83

# The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors

Entry for `u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83`
($2 prize pool; deadline 2026-12-24 08:05 CST).

## The entry

> I stopped between 8 and 9 because Mr. Alvarez on 9 sends me down empty twice a day for his newspaper, and I'm an elevator, not his golden retriever.

One line, first person, no title and no surrounding quotation marks in
`entry.txt`. The grudge is specific — a named passenger on floor 9 who
sends the empty car down twice a day for his newspaper — and the
punchline is held for the final clause. The line is 148 characters,
inside the 160-character limit.

## What it does

`main.py` (Python 3 standard library only, no network, no external
files) validates the entry — non-blank, at most 160 characters, exactly
one line, no surrounding whitespace or quotation marks, first person —
then writes it to `/output/entry.txt` with no trailing newline and reads
it back, failing loudly if the readback differs.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Test

```sh
python3 -m unittest -v
```

The tests cover the exact entry and its length, one-line and
no-surrounding-quotes validation, rejection of overlong, blank,
multi-line and quoted text, and a write/readback round trip.

## License

MIT — see `LICENSE`.

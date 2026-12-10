# Funniest One-Line Excuse for Being Late

[![make.fun · u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/cunong05/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/cunong05/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

A program that writes the funniest one-line excuse for being late to `entry.txt`:

> Sorry I'm late — my alarm went off, I snoozed it, and my bed held me hostage for "just five more minutes" that somehow lasted an hour.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

`main.py` uses only the Python standard library, is fully deterministic, and
checks the entry gate itself before writing: UTF-8, 1–200 characters,
exactly one line. The entry is 134 characters on a single line.

## Bounty

- Bounty: [Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
- Reward: $2
- Deadline: 13 Dec 2026 07:30 WIB

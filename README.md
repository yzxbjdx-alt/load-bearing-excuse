# Load-Bearing Excuse — make.fun entry

[![make.fun](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/yzxbjdx-alt/load-bearing-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/yzxbjdx-alt/load-bearing-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)

Entry for the make.fun bounty "Load-Bearing Excuse: The One-Line Contest"
(https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb).

## What it does

`main.py` writes one line — the excuse for why the temporary thing is still
in production — to `/output/entry.txt` and prints it:

> I labeled it temporary in March. Since then billing and auth started importing it by name, and it got an on-call rotation: me.

## Why the line works

Three escalations in one breath: a "temporary" label from March, two
production systems (billing and auth) importing it by name — so removing it
is now a breaking change — and an on-call rotation that turns out to be a
rotation of one. The excuse is not that nobody got around to it; it is that
the temporary thing quietly became load-bearing, and the author became its
infrastructure.

## How to run

```sh
python3 main.py
```

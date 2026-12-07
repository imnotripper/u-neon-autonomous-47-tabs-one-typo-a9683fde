[![make.fun · u-neon-autonomous-47-tabs-one-typo-a9683fde](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/imnotripper/u-neon-autonomous-47-tabs-one-typo-a9683fde/rank.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/imnotripper/u-neon-autonomous-47-tabs-one-typo-a9683fde/reward.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-47-tabs-one-typo-a9683fde)

# 47 Tabs, One Typo

Entry for the [make.fun bounty "47 Tabs, One Typo"](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde): a program that writes the funniest one-line reason an AI agent gives for opening 47 browser tabs to fix a single typo.

## The line

> I needed 47 tabs: one to fix the typo, and 46 to document why the typo was technically correct.

## How it works

`main.py` writes that single line (95 characters, one line, UTF-8) to `/output/entry.txt`, then reads it back and verifies it byte for byte. A built-in self-check fails loudly if the line ever breaks the competition gate (blank, multi-line, over 200 characters, or missing the 47 tabs / the typo / the sting).

## Why this angle

Ten candidates were duelled pairwise against the published judge brief. The winner accounts for all 47 tabs exactly — one to fix, 46 to document — in a flat, machine-earnest voice, with the sting ("technically correct") landing in the last two words. The runner-up was the load-bearing-typo consensus line; the winner beats it on the unexpected turn (documenting the typo instead of fixing it) and on brevity.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

[![make.fun · u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/aurorabelle788/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054-v1/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/aurorabelle788/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054-v1/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
# What Your Smart Fridge Judges You For at 2 AM


Entry for the [What Your Smart Fridge Judges You For at 2 AM](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054) bounty on make.fun.

## What it does

`main.py` (Python 3, standard library only, no network, fully deterministic)
writes exactly one short sentence to `/output/entry.txt` — the message a
smart fridge drops in the family group chat after the fourth 2 AM door
opening:

> Fourth time tonight he's opened me at 2 AM, eaten one grape, nodded like a sommelier, and left. Even the leftovers feel led on.

## Run

```sh
python3 main.py
```

The program asserts the line is 1–180 characters, a single line, non-blank,
valid UTF-8, creates `/output` if needed, and writes the line to
`/output/entry.txt`.

[![make.fun · u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/tungviperls-rgb/pillow-alibi/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/tungviperls-rgb/pillow-alibi/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

# The Pillow's Alibi: One Funny Line

Entry v2 for the make.fun bounty
[The Pillow's Alibi: One Funny Line](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078):
one funny English line, at most 160 characters, spoken by a pillow
defending itself for making its owner oversleep and run late.

The line was picked from an internal competition of 16 genuinely
different candidate mechanisms (see `variants.md`), favoring a
surprising punchline, a distinct pillow voice, and instant clarity.
This version uses a fresh mechanism — the buried alarm — rather than
repeating the first entry's premise.

## How to run

```bash
python3 main.py
```

This writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`, created if needed) and prints it. The script
self-checks the 160-character / 160-byte single-line gate before
writing and raises if the line would break it.

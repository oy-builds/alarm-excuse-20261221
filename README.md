[![make.fun · u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/oy-builds/alarm-excuse-20261221/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/oy-builds/alarm-excuse-20261221/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)

# Alarm Excuse

A tiny deterministic program that writes one short excuse for sleeping
through an alarm to `/output/entry.txt`. The line is validated in code
against the gate (UTF-8, 1–140 characters, a single non-blank line)
before it is written, and every run produces identical bytes.

Run it with:

```sh
python3 -P -s main.py
```

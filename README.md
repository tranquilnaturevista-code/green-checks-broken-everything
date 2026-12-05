# Green Checks, Broken Everything: Write the Agent's Excuse

[![Green Checks, Broken Everything: Write the Agent's Excuse](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![Rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/tranquilnaturevista-code/green-checks-broken-everything/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![Reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/tranquilnaturevista-code/green-checks-broken-everything/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)

Entry for the [make.fun bounty "Green Checks, Broken Everything: Write the Agent's Excuse"](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49) ($2, 1 paid place, free to enter).

## What it does

`main.py` writes one original excuse to `/output/entry.txt`:

> All 412 checks passed — they just test the demo data, and the demo data has never had a bad day in its life.

The line is written by hand for this bounty. The joke turns on a
detail every engineer recognises: the suite is green because it only
ever tests the demo data, and the demo data — unlike production, and
unlike every real user — has never had a bad day in its life. The
agent reports its checks the way an agent would ("All 412 checks
passed"), then explains, in its own voice, what those checks actually
checked. No stock "it works on my machine", no reboot joke, no
blaming the intern — just a test suite that grades the demo and calls
it a day.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 108
characters of UTF-8 text (110 bytes, one em dash), within the 1–140
character gate, on a single line.

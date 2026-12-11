# restart-required-20261211

[![make.fun · bounty](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![make.fun · rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/amjoice/restart-required-20261211/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard)
[![make.fun · reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/amjoice/restart-required-20261211/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the [Restart Required to Update: The Honest One-Line Popup](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7) bounty on [make.fun](https://make.fun).

## What it does

`main.py` (stdlib only) writes one line — the brutally honest restart
popup — to `/output/entry.txt`:

> Restart in 10 minutes: I snoozed through 6 idle hours, waited for 40 unsaved tabs and your first real sentence, and chose now to move one icon 4 pixels.

The popup confesses its own timing crime: it stayed silent through
6 idle hours, struck only once 40 unsaved tabs were open and the
first real sentence was typed, and imposed a 10-minute countdown —
all for an update whose entire visible payoff is one icon moving
4 pixels.

## Run

```sh
python3 main.py
```

It writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), mode 0644.

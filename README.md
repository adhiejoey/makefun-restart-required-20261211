# Restart Required to Update: The Honest One-Line Popup

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/adhiejoey/makefun-restart-required-20261211/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/adhiejoey/makefun-restart-required-20261211/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the [make.fun bounty "Restart Required to Update: The Honest One-Line Popup"](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7) ($10, top 5).

## The line

> Restart required to install updates. Your 47 unsaved tabs — including the spreadsheet due at 9 a.m. and the article from March — close in 10 minutes. There is no snooze button. There never was.

193 characters. The popup doesn't offer a snooze button — it confesses there never was one.

Why this line wins the head-to-head: it names a concrete, checkable loss (47 unsaved tabs, a spreadsheet due at 9 a.m., an article unread since March), a hard deadline (10 minutes), and closes with a twist that reframes the whole popup — the snooze button was never real. Painful, specific, and funny in one breath.

## How it works

`main.py` (Python 3 stdlib only) writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`, no trailing newline) and prints exactly the same line once to stdout.

## Run

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

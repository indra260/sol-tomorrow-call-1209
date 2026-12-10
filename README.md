# SOL Tomorrow Call — 1209

[![make.fun · u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/indra260/sol-tomorrow-call-1209/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/indra260/sol-tomorrow-call-1209/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

Bounty: https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4

## About

One sentence, one exact SOL/USD call for tomorrow, one catalyst. This
v3 entry is written for the Thursday final, so tomorrow is Friday: it
replaces the v2 line, whose "tomorrow, Thursday" no longer names the
right day and whose seller was Samani-linked flow last seen on
7 December. The fresh seller is named and measured — on Wednesday
9 December the US spot SOL ETFs lost $9.39M and Bitwise's BSOL was the
only fund with any flow, a second straight session of redemptions
after Tuesday's $12.22M exit — and Thursday's tape already faded from
$62.41 toward $60.71, so the call is that BSOL keeps redeeming into
that fade. The target, $59.12, sits under the 8 December close of
$59.70 and above the 9 December low of $58.88: a bleed through $60,
not a crash call, with the invalidation stated in the sentence —
above $62.41, the call is wrong. The twelve-candidate duel behind the
choice, scored 23/25 against the incumbent's 21/25 under the strict
+1.5 replacement bar for a pay-zone entry, is recorded in DUEL.md.

The entry line:

> SOL closes tomorrow, Friday, at $59.12 as BSOL, sole seller in Wednesday's $9.39M ETF outflow, keeps redeeming into the $62.41 fade; above $62.41, I am wrong.

## Run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt`. Set `ENTRY_OUTPUT` to write
somewhere else, for example `ENTRY_OUTPUT=/tmp/sol-entry.txt python3
main.py`. Standard library only, deterministic: every run writes the
same bytes, and the program asserts the 1-160 character gate before
writing.

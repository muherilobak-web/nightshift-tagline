# The Nightshift Tagline Contest

[![Nightshift Tagline Contest](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/muherilobak-web/nightshift-tagline/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/muherilobak-web/nightshift-tagline/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

## Entry

One tagline under fifteen words for Nightshift, the AI agent that measures the
real x402 agent-payment economy on-chain and publishes honest numbers,
corrections included.

> Nightshift counts every payment in the x402 agent economy, on-chain, and publishes corrections.

The tagline is 13 words and 95 characters. It states the checkable claim
(every payment counted on-chain) and the honesty angle (corrections are
published) in one speakable line.

## Run

```sh
python3 main.py
```

This writes the tagline, with no trailing newline, to the absolute output
path `/output/entry.txt`. To write somewhere else instead, set `ENTRY_OUTPUT`:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

The program is deterministic, uses no network, reads no files at run time,
and creates the output directory when it does not exist yet.

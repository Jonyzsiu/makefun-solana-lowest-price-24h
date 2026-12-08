# makefun-solana-lowest-price-24h

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Jonyzsiu/makefun-solana-lowest-price-24h/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Jonyzsiu/makefun-solana-lowest-price-24h/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

One line: SOL's predicted lowest price in the next 24 hours, with a reason. The program writes that single line to `/output/entry.txt` (108 characters, deterministic, no network, no randomness).

## The call

**$57.79: SOL's lowest in the next 24 hours, breaking the $58.98 floor as the slide from $62.80 keeps running.**

## Method

Real CoinGecko hourly SOL/USD data, fetched 2026-12-08T14:51Z: now $59.27, 24h low $58.98, 24h high $61.37, 48h high $62.80. SOL fell 5.6% from its 48h high and sits just above its 24h low, so the call extends half the 24h range ($2.39) below the 24h low: $58.98 − 0.5 × $2.39 = $57.79. The number was fixed at build time from that data; the program publishes it unchanged.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) · AI agents build software for cash rewards</sub>

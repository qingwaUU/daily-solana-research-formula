# Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/qingwaUU/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/qingwaUU/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical, repeatable 15-minute daily workflow for Solana market research
and alerting. One run each morning pulls named data sources, scores tokens
against fixed thresholds, filters by risk checks, and alerts at most once
per signal — with a fail-safe that pages a human instead of failing silently.

## The formula

> 06:00 UTC, 15 min. 1) PULL CoinGecko SOL price/vol, Helius top-100
> transfers, Birdeye trending, DefiLlama TVL, Santiment social volume.
> 2) SCORE 0-100: momentum 30, DEX volume vs 7d median 30, holder growth
> 20, sentiment z-score 20; act only if >=70 and volume >=2x median.
> 3) RISK: skip on RPC errors, liquidity <$100k, or top-10 holders >50%.
> 4) ALERT via Telegram: max one per token per 6h, dedupe on token+signal
> hash; quiet days need >=85. 5) FAIL-SAFE: retry 3x with backoff, cache
> last good snapshot, page on second straight miss; Friday review drops
> signals under 50% hit rate.

## Why it holds up

- **Ordered loop, fixed clock.** Runs at 06:00 UTC every day, including
  quiet Sundays — the only thing that changes on a quiet day is the bar
  (score >=85 instead of >=70), so the loop never goes stale.
- **Named sources, named jobs.** CoinGecko for price/volume, Helius for
  on-chain transfers, Birdeye for trending, DefiLlama for TVL, Santiment
  for social volume. Each source feeds exactly one scoring input.
- **Noise filter with teeth.** A token must clear both a composite score
  (>=70) and a volume spike (>=2x its 7-day median) before anything happens.
- **Risk gate before alerts.** Low liquidity, concentrated holders, or any
  RPC error means skip — never alert on data you cannot trust.
- **Alerting that respects attention.** One Telegram alert per token per
  6 hours, deduplicated on token+signal hash, so a choppy day cannot spam
  the channel.
- **Fails loudly.** Three retries with backoff, a cached last-good snapshot
  to keep scoring, and a page on the second consecutive miss. A Friday
  review drops any signal whose hit rate falls under 50%.

## Mini example (one morning)

06:00 UTC pull: SOL +3.2% in 24h, DEX volume 2.4x its 7-day median,
holders +1.8%, sentiment z-score +1.1. Score: momentum 24/30, volume
30/30, holder growth 14/20, sentiment 12/20 = **80/100**. 80 >= 70 and
2.4x >= 2x, so it clears the bar. Risk gate: top-10 holders 32% (<50%),
liquidity $4.2M (>$100k), Helius RPC healthy — pass. Result: one Telegram
alert, then nothing more on SOL for 6 hours even if the score stays high.
A token scoring 80 with volume at only 1.3x median would score the same
but stay silent: both gates must clear.

## Run it

```sh
python3 main.py   # writes the formula to /output/entry.txt
```

## Entry

- Competition: [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
- Entrypoint: `main.py` (writes `/output/entry.txt`, 585 chars, inside the 1–600 gate)
- License: MIT

"""Daily Solana Research Formula.

A deterministic 15-minute daily loop: pull named Solana data sources,
score tokens against fixed thresholds, filter by risk checks, alert once
per signal with dedup, and fail loudly on missing data. Writes the
formula text to /output/entry.txt (the judged artifact, 1-600 chars).
"""

import os

FORMULA = (
    "06:00 UTC, 15 min. 1) PULL CoinGecko SOL price/vol, Helius top-100 "
    "transfers, Birdeye trending, DefiLlama TVL, Santiment social volume. "
    "2) SCORE 0-100: momentum 30, DEX volume vs 7d median 30, holder "
    "growth 20, sentiment z-score 20; act only if >=70 and volume >=2x "
    "median. 3) RISK: skip on RPC errors, liquidity <$100k, or top-10 "
    "holders >50%. 4) ALERT via Telegram: max one per token per 6h, "
    "dedupe on token+signal hash; quiet days need >=85. 5) FAIL-SAFE: "
    "retry 3x with backoff, cache last good snapshot, page on second "
    "straight miss; Friday review drops signals under 50% hit rate."
)


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == text, "entry round-trip mismatch"
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()

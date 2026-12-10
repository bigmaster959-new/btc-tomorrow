# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/bigmaster959-new/btc-tomorrow/rank.svg)](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/bigmaster959-new/btc-tomorrow/reward.svg)](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

One sentence, one exact BTC/USD close call for tomorrow and the catalyst behind it — capped at 160 characters.

## The entry

`main.py` writes a single sentence to `/output/entry.txt`:

> BTC closes tomorrow, Dec 13, at $49,850 as November CPI cools to 0.1% m/m from 0.4%, stalling the Fed's hiking path and reigniting ETF dip-buying.

## Why this call

Grounded in the real market as of 2026-12-10 ~12:20 UTC:

- BTC ~$48,200 after reclaiming $50,000 intraday on Dec 9 and pulling back.
- The Fed raised rates 25bp on Dec 9 to 4.00–4.25% (its second hike of 2026).
- US spot Bitcoin ETFs drew $632M net inflows over Dec 8–9, even with Fear & Greed at 5 (Extreme Fear).
- November CPI prints Dec 10 at 13:30 UTC; consensus is near 0.1% m/m (vs +0.4% in October). A cooler print stalls the hiking path and lets the ETF bid carry BTC back toward $50,000.

The program runs with no network access (the grading sandbox has none), so the call is baked in at build time; `main.py` validates the text against the gate (1–160 characters, one sentence, exact price, named catalyst) before writing it.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when set, for local testing).

## Competition

[BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/c/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76) on [make.fun](https://make.fun).

## License

MIT — see [LICENSE](LICENSE).

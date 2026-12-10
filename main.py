#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD close call for tomorrow to /output/entry.txt.

The call is a fixed line written by hand at build time, grounded in the real
market as of 2026-12-10 ~12:20 UTC:

- BTC ~$48,200 (Coinbase $48,171; Binance $48,234), after reclaiming $50,000
  intraday on Dec 9 and pulling back.
- The Fed RAISED rates 25bp on Dec 9 to 4.00-4.25% (second hike of 2026),
  with the dot plot pointing to two to three more hikes in 2027.
- US spot Bitcoin ETFs took in $632M net over Dec 8-9 (Farside/Decrypt),
  even as Fear & Greed sat at 5 (Extreme Fear).
- November CPI prints Dec 10 at 13:30 UTC; consensus is near 0.1% m/m
  (vs +0.4% in October) and ~3.6-3.7% y/y. A cooler print stalls the
  hiking path and lets the ETF bid carry BTC back toward $50,000.

No network access is used at run time: the grading sandbox has none, so the
call is baked into the program at build time. The program only writes the
text to /output/entry.txt.
"""

import os
import re
import sys

ENTRY = (
    "BTC closes tomorrow, Dec 13, at $49,850 as November CPI cools to "
    "0.1% m/m from 0.4%, stalling the Fed's hiking path and reigniting "
    "ETF dip-buying."
)

# The gate (competition.yaml / RULES.txt): /output/entry.txt must be UTF-8
# text of 1 to 160 characters, not only white space. The judge brief adds:
# one sentence, an exact BTC/USD close price, one named catalyst, no hedge.
MAX_CHARS = 160
CATALYST = "CPI"  # the single named macro catalyst in the call


def validate(text: str) -> list[str]:
    """Check the entry against the gate and the judge brief. Returns errors."""
    errors = []
    if not text or not text.strip():
        errors.append("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        errors.append(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if text != text.strip() or "\n" in text or "\r" in text:
        errors.append("entry must be one line with no surrounding whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append(f"entry is not UTF-8: {exc}")
    # One sentence: exactly one sentence-terminating period, at the end.
    # (Decimal points in "0.1%" / "0.4%" have no space after them, so they
    # do not count as sentence breaks.)
    if not text.endswith("."):
        errors.append("entry must end with a period (one sentence)")
    if text.count(". ") > 0 or text.count("!") > 0 or text.count("?") > 0:
        errors.append("entry must be a single sentence")
    if not re.search(r"\$\d[\d,]*", text):
        errors.append("entry must state an exact BTC/USD price")
    if CATALYST not in text:
        errors.append(f"entry must name its catalyst ({CATALYST})")
    return errors


def main() -> int:
    errors = validate(ENTRY)
    if errors:
        for err in errors:
            print(f"VALIDATION FAILED: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"validated OK: 1 sentence, {len(ENTRY)} chars, exact price + catalyst")
    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

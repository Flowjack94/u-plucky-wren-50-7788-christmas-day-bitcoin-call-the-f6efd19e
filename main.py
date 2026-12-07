#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes one short BTC outlook (1-800 chars) to /output/entry.txt.
Standard library only; no network, no secrets.
"""
import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, up 7% in a day after a weekend "
    "washout to $40,950 \u2014 its lowest since January 2024 \u2014 on fears AI advances "
    "threaten current encryption. The bounce reclaimed $43,000\u2013$47,300, but "
    "December is still down 21% from its $61,500 open. Three things decide "
    "Christmas: the washout flushed leverage, so forced selling is spent; spot "
    "ETF flows turned back to buying under $45,000; and thin holiday liquidity "
    "magnifies moves both ways. The April 2024 halving still caps new supply "
    "near 450 BTC a day. The risk is a second AI-fear leg or year-end tax-loss "
    "selling retesting $43,000. Call: Bitcoin closes Christmas Day 2026 at "
    "$48,500, range $43,000\u2013$52,000, confidence 55%. Wrong if a daily close "
    "below $43,000 before Christmas on a fresh macro shock or ETF outflows."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()

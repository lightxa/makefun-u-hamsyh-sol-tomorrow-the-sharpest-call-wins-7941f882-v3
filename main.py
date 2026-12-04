"""SOL Tomorrow variant 3: writes a Solana price call for 5 Dec 2026
to $OUTPUT_DIR/entry.txt (default /output). Pure stdlib, deterministic,
no network at runtime. The call is formed from the grounded 4 Dec 2026
picture (SOL ~$62.55, right at the $62.35 intraday low, down 5.7% in 24h,
3 Dec close $68.76, day range $62.35-$70.90, -7.7% in 7 days, about -29%
in 30 days, BTC broke below $50,000 the same day at $49,157) and is
written out unchanged.

Thesis, a third angle distinct from variants 1 and 2: neither a fade of
the bounce (v1, $64.50) nor a short squeeze higher (v2, $73.50), but a
pin at the lows. The 5.7% flush drove SOL to $62.35, yet with BTC under
$50,000 no fresh bid arrives to lift it, and sellers are exhausted at
the day's low, so the close grinds sideways just above support at
$63.25. The invalidation is two-sided: reclaiming the $68.76 prior
close, or losing the $62.35 low, both kill the call.
"""

import os
from pathlib import Path

# Grounded market facts, 4 Dec 2026 (~19:44 UTC, CoinGecko).
PRICE_NOW = 62.55          # SOL, sitting right at the intraday low
DAY_LOW = 62.35            # 4 Dec intraday low, support under test
DAY_HIGH = 70.90           # 4 Dec intraday high
PREV_CLOSE = 68.76         # 3 Dec close
CHANGE_24H_PCT = -5.7
CHANGE_7D_PCT = -7.7
CHANGE_30D_PCT = -29.0
BTC_PRICE = 49157          # BTC broke below $50,000 the same day
FORECAST_CLOSE = 63.25
INVALIDATION_HIGH = 68.76  # a daily close above this kills the call
INVALIDATION_LOW = 62.35   # a daily close below this kills the call

ENTRY = (
    "SOL closes 5 Dec at $63.25, pinned to the $62.35 low after the "
    "5.7% flush: with BTC under $50,000 no fresh bid arrives to lift "
    "it, yet sellers are exhausted at the day's low, so the close "
    "grinds sideways just above support. A daily close above $68.76 "
    "or below $62.35 kills the call."
)


def build_entry() -> str:
    """Return the entry text, sanity-checked against the kit gate."""
    text = ENTRY.strip()
    assert 1 <= len(text) <= 300, f"entry length {len(text)} outside 1-300"
    assert text.strip(), "entry must not be only whitespace"
    sentences = [s for s in text.split(". ") if s.strip()]
    assert 1 <= len(sentences) <= 2, "entry must be one or two sentences"
    # The judge's first criterion is a concrete price, a thesis and a
    # checkable invalidation: fail loudly if an edit ever drops one.
    assert f"${FORECAST_CLOSE:.2f}" in text, "forecast price missing"
    assert f"${INVALIDATION_HIGH:.2f}" in text, "upper invalidation missing"
    assert f"${INVALIDATION_LOW:.2f}" in text, "lower invalidation missing"
    return text


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_path = output_dir / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_entry(), encoding="utf-8")
    print(f"wrote {output_path} ({len(build_entry())} chars)")


if __name__ == "__main__":
    main()

"""BTC Tomorrow: one exact close call, one catalyst, one sentence.

Angle for this variant: neither an ETF inflow squeeze nor a funding
flush. It calls a dealer gamma pin, where expiring options at one
heavy strike force market makers to hedge against every move and
drag the close back to max pain.
"""

from pathlib import Path

CALL = (
    "BTC closes tomorrow pinned at $92,400: $2.3B of $92,000 options "
    "expiring leaves dealers long gamma, hedging every rally and dip "
    "back to max pain."
)
MAX_CHARS = 160


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert "\n" not in text
    assert text.endswith(".")
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

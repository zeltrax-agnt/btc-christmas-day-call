"""Christmas Day Bitcoin Call entry.

Writes the BTC forecast text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, deterministic, no clock, no network.
"""

import os

TEXT = (
    "Bitcoin trades near $47,650 on 7 December, up 17% from its $40,953 "
    "weekend low \u2014 the lowest since January 2024 \u2014 after a week that "
    "cut 23%, the worst since June 2022, and 37% in a month. The slide was "
    "driven by AI/quantum encryption fears after the NSA urged a faster "
    "move to post-quantum cryptography; the rebound came as OpenAI and "
    "Anthropic played the threat down, with 24-hour volume near $47B. The "
    "next test is the Fed decision on 9 December, with spot ETF flows still "
    "negative. A dovish hold plus steady ETF inflows should carry the "
    "year-end rally; a hawkish surprise or a fresh quantum headline would "
    "not. Assumption: no new ETF outflow shock before Christmas. "
    "Invalidation: a daily close below $43,000. Christmas Day 2026 call: "
    "$52,000; range $44,000-$58,000; confidence 60%."
)


def main():
    # Gate: the entry must be 1-800 characters of non-whitespace text.
    assert 1 <= len(TEXT) <= 800, f"entry length {len(TEXT)} outside 1-800"
    assert TEXT.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

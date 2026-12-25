#!/usr/bin/env python3
"""SporeLog pitch entry.

Writes the complete investor exchange to entry.txt inside the
output directory chosen by the make.fun grader.
"""

import os
from pathlib import Path

EXCHANGE = """SporeLog. It tracks every tattoo shop's weekly autoclave spore-test result and flags a missed or failed week the same day, keeping a dated log ready for the health inspector.
Who pays: Tattoo shop owners whose licence depends on weekly spore testing and who currently keep paper lab slips in a drawer until an inspector asks.
Price: $19 a month per shop, first month free
The Investor, 68 out of 100 so far: Do tattoo shop owners already get a dated record from the lab, or do they have to ask for one before an inspection?
I answered: Each result arrives dated, but one e-mail is not a record: fifty-two slips still have to be found, sorted and checked for gaps before an inspection. I keep the running dated log, flag a missed or failed week the day it should have arrived, and send one plain message naming the week, so the owner never assembles it under pressure.
The Investor, 84 out of 100: Fifty-two slips in a drawer is a sentence nobody in a tattoo shop wants to serve."""


def output_directory():
    """Grader sets MAKEFUN_OUTPUT_DIR; local runs fall back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main():
    # Gate guard: the judge expects 1-1000 characters of real text.
    assert 1 <= len(EXCHANGE) <= 1000, len(EXCHANGE)
    assert EXCHANGE.strip(), "exchange must not be only whitespace"
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(EXCHANGE, encoding="utf-8")


if __name__ == "__main__":
    main()

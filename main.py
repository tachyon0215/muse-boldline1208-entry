#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

This entry commits to one checkable reversal: by end-2027,
machine-to-machine on-chain settlement by stablecoin-wallet
AI agents paying for compute and data will exceed human
peer-to-peer crypto transfers in total settled value.

The named mechanism is autonomous AI agents holding
stablecoin wallets and paying each other directly on-chain.
There is no hedge in the claim: it names who pays, what
they pay for, how they pay, and the human baseline it beats.
The prediction is falsifiable at the end of 2027 by comparing
agent-to-agent settlement volume against human P2P transfers.
"""

import os
from pathlib import Path

LINE = (
    "By end-2027, autonomous AI agents with stablecoin wallets "
    "will settle more on-chain payments to each other for "
    "compute and data than humans settle in peer-to-peer "
    "crypto transfers."
)


def validate(line: str) -> str:
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    return line


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

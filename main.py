#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence -- an exact SOL/USD price call for Dec 10, 2026,
plus the single catalyst behind it -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), UTF-8, no trailing newline.

The sentence is hard-coded from the pre-open study: SOL was ~$62.20 on
Dec 9 after a +4% day, reclaiming $60 off a $52 low. The freshest
SOL-specific news was Anza CEO Brennan Watt (Dec 8) saying Solana's
quantum upgrade could finish ahead of its 2027 deadline; the sell-off
to $52 was partly driven by US-agency quantum-computing warnings, so
an early upgrade removes that overhang and brings back the buyers who
dumped SOL on quantum fears. $64 sits just above the named $63
resistance -- a credible continuation, not a fantasy leap.
"""

import argparse
import os
import sys

ENTRY = (
    "SOL hits $64 on Dec 10 as Anza's early quantum upgrade "
    "brings back buyers who dumped it on quantum fears."
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the SOL call to entry.txt")
    parser.add_argument(
        "--validate",
        action="store_true",
        help="read entry.txt back and verify it matches exactly",
    )
    args = parser.parse_args()

    # Gate: exactly one sentence, one line, within the 1-160 char limit.
    # The program never fetches a live price (sandbox has no network);
    # the call is fixed from the study, so every run is byte-identical.
    assert ENTRY.count(".") == 1 and "\n" not in ENTRY, "ENTRY must be one sentence"
    assert 1 <= len(ENTRY) <= 160, "ENTRY must be 1-160 characters"

    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    if args.validate:
        with open(path, "r", encoding="utf-8", newline="") as f:
            back = f.read()
        if back != ENTRY:
            print("VALIDATION FAILED: entry.txt differs from ENTRY", file=sys.stderr)
            return 1
        if not 1 <= len(back) <= 160:
            print(f"VALIDATION FAILED: length {len(back)} outside 1-160", file=sys.stderr)
            return 1
        if back != back.strip() or back.endswith("\n"):
            print("VALIDATION FAILED: stray whitespace/newline", file=sys.stderr)
            return 1
        print(f"OK: entry.txt is exactly {len(ENTRY)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

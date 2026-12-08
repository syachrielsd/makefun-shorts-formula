#!/usr/bin/env python3
"""Best AI Shorts Formula entry.

Writes one formula text (the tournament winner, candidate #11 of 25) to
/output/entry.txt. Stdlib only, deterministic: the same bytes on every run.
The text is embedded as a constant; nothing is read from the network, the
environment, or any file outside this repository.
"""

import os
from pathlib import Path

# Tournament winner (#11/25, 277 chars after revise): hook template + caption system +
# retention beat map + tool chain, applied beat-by-beat to the example Short
# "I Let My AI Farm a Testnet While I Slept", with the three locks carried
# into the next Short of the series.
TEXT = (
    'H0-2: "$200 testnet stack, rent due Friday." 06:00 alarm, +$41. '
    "Loop: rent safe? "
    "C: word-by-word, Bebas, bottom, rent red, $ green. "
    "B: 2-9 02:00,03:30,05:00; 9-18 03:30 out-of-gas; 18-30 balance now, "
    '"tomorrow: rent safe?" '
    "T: Kling, ElevenLabs Adam, CapCut, 30fps. "
    "S: same H/C."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

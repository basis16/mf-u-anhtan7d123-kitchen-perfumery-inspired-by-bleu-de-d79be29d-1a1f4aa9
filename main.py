#!/usr/bin/env python3
"""Write the Kitchen Perfumery recipe entry to entry.txt.

Dependency-free and deterministic: no network, no randomness.
The output directory is /output by default and can be overridden
with the MAKEFUN_OUTPUT_DIR environment variable (used for local tests).
"""

import os
from pathlib import Path

ENTRY = """Inspired-by (not the proprietary formula) - 30g bottle, ~15% fragrance:
Base: cedarwood 1.2g, sandalwood 0.9g, frankincense (incense) 0.4g
Heart: ginger 0.5g
Top: lemon 0.7g, grapefruit 0.6g, mint 0.2g
Carrier: 25.5g perfumer's alcohol (95% ethanol)
Mix: weigh the oils into a dark glass bottle base-first, then ginger, then citrus and mint last; swirl 1 minute. Add the alcohol, cap, and shake gently.
Macerate: rest cool and dark for 2-3 weeks, shaking once daily the first week; the citrus softens and the woods come forward. Decant into a spray bottle, leaving any sediment behind.
Safety: patch-test one spray inside the elbow and wait 24 hours; skip use if it itches or reddens, and keep citrus oils off sun-exposed skin."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()

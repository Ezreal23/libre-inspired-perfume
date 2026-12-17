#!/usr/bin/env python3
"""Kitchen perfumery: an original Libre-inspired perfume recipe."""
import os
from pathlib import Path

RECIPE = """Libre-Inspired Perfume (original, not the proprietary formula)
Makes one 30ml bottle, 20g total (15% fragrance). Cosmetic-grade oils; 0.1g scale.
Top: lavender oil 0.4g, mandarin oil 0.5g, blackcurrant fragrance oil 0.1g, petitgrain oil 0.2g.
Heart: lavender oil 0.4g, orange blossom oil 0.4g, jasmine oil 0.3g.
Base: musk fragrance oil 0.3g, vanilla oil 0.2g, cedar oil 0.1g, ambergris-type fragrance oil 0.1g.
Perfumer's alcohol 17g.

Tare the clean bottle on the scale. With a pipette, add base, heart, then top oils (3g total). Add alcohol to 20g, cap, shake 30 seconds. Macerate 14 days cool and dark, shaking gently daily; rest 2 days, then spray. Lavender-led, bright and floral over warm musk-vanilla.
Patch test inside your elbow for 24 hours; do not wear if red or itchy.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

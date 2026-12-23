"""An inspired-by Santal 33 formula, written the perfumer's way.

This brief rewards a working formula over evocation: top, heart
and base in grams, a stated dilution, amounts that add up, a
warm sandalwood-led balance, and specific safety cautions. So the
entry is a bench formula -- 20.0 g of concentrate built in three
accords, diluted 20:80 in ethanol and water to a 100 g batch --
with the trace materials (isobutyl quinoline, rectified birch
tar) kept at the levels a perfumer would actually weigh.
"""
import os
from pathlib import Path

# (accord, grams, material). Concentrate totals 20.0 g.
FORMULA = [
    ("top", 1.40, "cardamom oil"),
    ("top", 1.15, "Hedione"),
    ("heart", 0.90, "orris butter (iris)"),
    ("heart", 0.25, "violet leaf absolute"),
    ("heart", 1.10, "cypriol oil (papyrus)"),
    ("heart", 0.15, "isobutyl quinoline (leather)"),
    ("heart", 0.05, "rectified birch tar"),
    ("base", 5.20, "Australian sandalwood oil"),
    ("base", 4.60, "ambroxan"),
    ("base", 3.00, "Iso E Super"),
    ("base", 2.20, "Atlas cedarwood oil"),
]
ETHANOL_GRAMS = 78.0   # 190-proof perfumer's alcohol
WATER_GRAMS = 2.0      # distilled water; 20:80 dilution overall

ENTRY = """Inspired-by Santal 33, 100 g at 20% (20:80)

TOP: cardamom oil 1.40 g, Hedione 1.15 g.
HEART: orris butter (iris) 0.90 g, violet leaf absolute 0.25 g, cypriol oil (papyrus) 1.10 g, isobutyl quinoline (leather) 0.15 g, rectified birch tar 0.05 g.
BASE: Australian sandalwood oil 5.20 g, ambroxan 4.60 g, Iso E Super 3.00 g, Atlas cedarwood oil 2.20 g.
Concentrate 20.00 g + perfumer's alcohol 78.0 g + distilled water 2.0 g = 100 g.

Method: weigh base, heart, then top into glass; quinoline and birch tar last, drop by drop -- both swamp a blend past these weights. Rest concentrate 7 days dark. Add alcohol and water; swirl until ambroxan clears (warm-water bath, never flame). Macerate 21 days cool and dark, shaking every few days; chill overnight, coffee-filter. Iris and leather round out in week three.

Safety: patch-test inner elbow 24 h before wearing; stop if it itches or reddens. Mask for ambroxan powder, rectified birch tar only, off broken skin, away from eyes, children, flame."""


def compose():
    concentrate = sum(g for _a, g, _m in FORMULA)
    assert abs(concentrate - 20.0) < 1e-9, concentrate
    assert abs(concentrate + ETHANOL_GRAMS + WATER_GRAMS - 100.0) < 1e-9
    for accord in ("top", "heart", "base"):
        assert accord.upper() in ENTRY
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    return ENTRY


if __name__ == "__main__":
    text = compose()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(len(text), "characters")

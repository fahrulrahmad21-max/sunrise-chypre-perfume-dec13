"""Sunrise Chypre: an original inspired-by perfume recipe.

The text is assembled from named parts (intro, base, heart, top,
finish) so each layer of the blend can be checked on its own
before the entry file is written. Gate: 1-800 characters.
"""

import os

INTRO = (
    "Sunrise Chypre, a 10 ml weekend blend inspired by Coco Mademoiselle.\n"
    "You need a 10 ml spray bottle, 8 ml perfumer's alcohol (or vodka), droppers."
)
BASE = (
    "1) Base first: add patchouli 6 drops, vetiver 2, vanilla 4, white musk "
    "fragrance oil 4. Swirl; this warm floor stops the citrus vanishing."
)
HEART = (
    "2) Heart: May rose 8 drops, jasmine 6, lychee fragrance oil 3 "
    "for the juicy lift."
)
TOP = "3) Top: Sicilian orange 10 drops, bergamot 8."
FINISH = (
    "4) Top up with alcohol, cap, shake 30 seconds.\n"
    "5) Rest 48 hours in a dark cupboard, shaking daily; no long maceration.\n"
    "Spray once on wrist: bright orange first, rose-jasmine middle, soft "
    "patchouli-vanilla-musk last. Patch-test; keep from eyes and flames."
)

PARTS = [INTRO, BASE, HEART, TOP, FINISH]
ENTRY = "\n".join(PARTS)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

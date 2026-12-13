LINE = """Sunrise Chypre, a 10 ml weekend blend inspired by Coco Mademoiselle.
You need a 10 ml spray bottle, 8 ml perfumer's alcohol (or vodka), droppers.
1) Base first: add patchouli 6 drops, vetiver 2, vanilla 4, white musk fragrance oil 4. Swirl; this warm floor stops the citrus vanishing.
2) Heart: May rose 8 drops, jasmine 6, lychee fragrance oil 3 for the juicy lift.
3) Top: Sicilian orange 10 drops, bergamot 8.
4) Top up with alcohol, cap, shake 30 seconds.
5) Rest 48 hours in a dark cupboard, shaking daily; no long maceration.
Spray once on wrist: bright orange first, rose-jasmine middle, soft patchouli-vanilla-musk last. Patch-test; keep from eyes and flames."""
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

#!/usr/bin/env python3
"""Write one DIY Baccarat Rouge 540 home recipe to /output/entry.txt.

Stdlib only, deterministic: the same recipe text on every run.
"""

import argparse
import os

RECIPE = """Baccarat Rouge 540 at home - inspired-by recipe (not the commercial formula).

Concentrate, 40 drops = 2 ml. Base first: oakmoss absolute 2, ambroxan 10% 3, cedarwood 6, fir balsam 5, sugar-cane absolute 4. Heart: amberwood 6, ambergris tincture 4. Top last: jasmine absolute 8, saffron absolute 2. Stir after each note.

Dilution: add 8 ml perfumer's alcohol (190 proof) for 10 ml at 20% parfum strength.

Macerate 4 weeks in a dark glass bottle, cool and dark; shake once a week. Done when the saffron-amberwood-balsam spine smells like one scent.

Wear: 1-2 sprays on wrists and neck, never rub. Store cool, dark, upright. Patch-test first - oakmoss and saffron can irritate sensitive skin.

Buy absolutes and aroma chemicals from a perfumery supplier (Perfumer's Apprentice, Creating Perfume) or an essential-oil shop."""


def main():
    parser = argparse.ArgumentParser(
        description="Write the Baccarat Rouge 540 home recipe to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args()
    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()

"""Fried Rice Recipe entry: writes one complete recipe to entry.txt.

Deterministic, offline, stdlib only. Writes to MAKEFUN_OUTPUT_DIR when
set, otherwise to a local ./output directory next to this file.
"""

import os
import sys

RECIPE = """BROWN-BUTTER MISO FRIED RICE

SAUCE: 1 tbsp white miso, 1 tbsp soy, 1 tsp mirin, 1 tsp sesame oil, 1/2 tsp sugar.
PROTEIN: 150 g chicken thigh, diced, in 1 tsp soy + 1/2 tsp cornstarch.
VEG: 100 g peas, 80 g sweetcorn. EGG: 2 beaten, pinch of salt.
AROMATICS: 3 garlic, 1 tbsp ginger, 1 chilli, 2 spring onions, sliced.

1. Wok on high till smoking. Fry chicken in 1 tbsp oil 3 min; set aside.
2. Brown 25 g butter, 1 min; fry garlic, ginger, chilli 30 sec.
3. Add 300 g cold day-old rice; press flat, char 90 sec, toss.
4. Sauce round the wok edge, not on rice; toss 1 min to caramelise.
5. Push rice aside; scramble eggs 45 sec, fold in. Add chicken, peas, corn; toss 1 min. Spring onions on top.

VARIATIONS: (1) Breakfast: bacon for chicken, fried egg on top. (2) Vegan: smoked tofu, oil for butter, mushrooms.

TIPS: (1) Cold day-old rice only; warm rice clumps. (2) Hottest wok, small batches; crowding kills smoke. (3) Sauce on hot metal, not rice; it glazes, not soaks."""


def main():
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
        if not out_dir:
            out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        text = RECIPE.strip() + "\n"
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except Exception as exc:  # write what we can, still exit 0
        try:
            out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
                os.path.dirname(os.path.abspath(__file__)), "output"
            )
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(RECIPE.strip() + "\n")
        except Exception:
            print("render failed: %s" % exc, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())

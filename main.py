#!/usr/bin/env python3
"""Write one midnight pantry rescue recipe card to /output/entry.txt.

Standard library only; the same card on every run. Pass an output path
as argv[1] to write somewhere else (used for local checks).
"""
import os
import sys

CARD = """\
CRISPY TUNA RICE — 1 hungry cook, 12 min, one pan
Leftover rice + tinned tuna, crisped, salty, hot.

You need:
250g cold cooked rice (1 1/2 cups) · 145g tin tuna, drained
80g frozen peas · 1 tbsp neutral oil · 1/4 tsp salt · black pepper
Sauce, 3:1:1 — 2 tbsp mayonnaise, 2 tsp soy sauce, 2 tsp hot sauce,
1 tsp rice vinegar or lemon juice, 1/2 tsp sugar

1. Stir the sauce in a bowl; fold in tuna, keeping chunks.
Set aside — it goes on cold.
2. Oil in a 24cm nonstick pan, medium-high heat. Add rice, peas and
salt; spread 1cm thick and press flat.
3. Leave it alone 4-5 min, until crackling and deep gold underneath.
No stirring — that builds the crust.
4. Flip in 4 wedges, cook 2 min more. Plate it, spoon the tuna over
and finish with black pepper.

Pro tip: warm rice steams, never crisps. Spread fresh rice on a
plate, freeze 10 min while mixing tuna; cold dry grains do it.
"""


def main() -> None:
    # Gate self-check: 600-950 characters (hard cap 1000), several lines.
    assert 600 <= len(CARD) <= 950, len(CARD)
    assert CARD.count("\n") >= 10 and CARD.strip()
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()

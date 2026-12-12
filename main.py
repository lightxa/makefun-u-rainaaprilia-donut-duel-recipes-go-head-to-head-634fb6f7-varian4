"""Yuzu black sesame tangzhong donuts.

Writes one complete donut recipe to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

TITLE = "Yuzu Black Sesame Tangzhong Donuts (12)"
INTRO = "Soft rings, nutty sesame, bright yuzu glaze."

INGREDIENTS = [
    "Tangzhong: 25g bread flour, 125g milk.",
    (
        "Dough: 375g bread flour, 50g sugar, 7g instant yeast, "
        "6g salt, 80g milk (35C), 1 egg (50g), 45g soft butter, "
        "20g toasted black sesame."
    ),
    (
        "Glaze: 180g icing sugar, 35g yuzu juice, 10g milk, "
        "1g salt, 10g toasted black sesame."
    ),
]

METHOD = [
    (
        "1. Whisk tangzhong in a pan; cook, stirring, to 65C until "
        "thick like custard. Cool 10 min."
    ),
    (
        "2. Mix flour, sugar, yeast, salt, milk, egg and tangzhong. "
        "Knead 6 min; add butter in 3 pieces and sesame, knead "
        "6-8 min until smooth and stretchy without tearing."
    ),
    (
        "3. Proof covered 60-75 min at 26C until doubled. Roll "
        "1.5cm thick, cut 12x8cm rings with 3cm holes on parchment. "
        "Proof 30-40 min until puffy; a dent springs back slowly."
    ),
    (
        "4. Heat 5cm neutral oil to 175C. Fry 3 at a time, 60-75 sec "
        "per side, deep golden with a pale ring. Drain 5 min; "
        "recheck oil between batches."
    ),
    (
        "5. Whisk glaze to thick ribbons. Dip tops, sprinkle sesame, "
        "set 10 min. Eat warm."
    ),
]


def build_entry():
    lines = [TITLE, INTRO, *INGREDIENTS, *METHOD]
    return "\n".join(lines) + "\n"


def main():
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()

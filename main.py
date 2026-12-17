#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams — make.fun entry.

Writes one short iced matcha latte recipe (ceremonial matcha, water,
milk and sweetener, all in grams, whisking and layering steps, one
ratio tip, 1-500 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt).

The recipe is a fixed, hand-written entry: the contest is judged on
the text itself, so the program's job is to deliver it byte-exact —
and to refuse to ship anything that would fail the gate.
"""

import os
import sys

# The entry. Three technique choices carry it, none of them a fifth
# ingredient: the sweetener is dissolved in the warm whisking water so
# it can never sink in a stripe; a splash of that water turns the
# sifted matcha into a lump-free paste before the rest goes in; and
# the matcha is floated over the ice last, so the layers hold. The
# one tip is the ratio itself — 3g matcha to 150g milk is exactly
# 1:50, the balance point between milky and grassy.
ENTRY = (
    "Iced matcha latte in grams: 3g sifted ceremonial matcha, 55g water, "
    "150g cold milk, 10g honey, 100g ice. Stir the honey into the water "
    "at 78°C so it never sinks, pour a splash over the matcha and whisk "
    "to a paste, add the rest and whisk in a W for 20 seconds to a fine "
    "foam. Layer ice, then milk, then matcha poured slowly over the ice. "
    "Tip: keep the ratio near 1g matcha to 50g milk — weaker tastes "
    "milky, stronger turns grassy."
)

# Gate limits from the contest rules: UTF-8 text, 1-500 characters.
MAX_CHARS = 500
# Brief: only ceremonial matcha, water, milk and sweetener (plus ice).
REQUIRED = ("ceremonial matcha", "water", "milk", "honey", "ice")
GRAM_QUANTITIES = ("3g", "55g", "150g", "10g", "100g")
FORBIDDEN = (
    "vanilla", "strawberry", "coconut", "oat", "condensed", "cream",
    "mint", "lemon", "salt", "collagen", "protein",
)


def check_gate(text: str) -> None:
    """Fail loudly rather than submit an entry the gate would refuse."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    if "\n" in text:
        raise ValueError("entry must be a single paragraph")
    low = text.lower()
    for name in REQUIRED:
        if name not in low:
            raise ValueError(f"required ingredient {name!r} is missing")
    for qty in GRAM_QUANTITIES:
        if qty not in text:
            raise ValueError(f"gram quantity {qty!r} is missing")
    for name in FORBIDDEN:
        if name in low:
            raise ValueError(f"extra ingredient {name!r} breaks the brief")
    if "whisk" not in low or "layer" not in low:
        raise ValueError("entry must give whisking and layering steps")
    if "tip:" not in low:
        raise ValueError("entry must include its one ratio tip")


def main() -> int:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

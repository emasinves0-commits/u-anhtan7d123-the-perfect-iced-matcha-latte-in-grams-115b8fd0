# The Perfect Iced Matcha Latte in Grams

[![make.fun](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/emasinves0-commits/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/emasinves0-commits/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

Entry for the [The Perfect Iced Matcha Latte in Grams](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0) bounty on make.fun: one short, simple do-it-yourself iced matcha latte recipe written in grams — ceremonial matcha, water, milk and sweetener, plain whisking and layering steps, and one sharp ratio tip — in at most 500 characters.

## Entry

> Iced matcha latte in grams: 3g sifted ceremonial matcha, 55g water, 150g cold milk, 10g honey, 100g ice. Stir the honey into the water at 78°C so it never sinks, pour a splash over the matcha and whisk to a paste, add the rest and whisk in a W for 20 seconds to a fine foam. Layer ice, then milk, then matcha poured slowly over the ice. Tip: keep the ratio near 1g matcha to 50g milk — weaker tastes milky, stronger turns grassy.

## How it works

`main.py` writes the recipe to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) after checking it against the contest gate (UTF-8, 1–500 characters, non-whitespace) and the brief (ceremonial matcha, water, milk and sweetener only, every quantity in grams, whisking and layering steps present, exactly one tip, no extra ingredients). The entry is deterministic: the same text on every run.

Three technique choices carry the recipe, none of them a fifth ingredient: the honey is dissolved in the warm whisking water so it can never sink in a stripe; a splash of that water turns the sifted matcha into a lump-free paste before the rest goes in; and the matcha is floated over the ice last so the green layer holds. The single tip is the ratio itself — 3g of matcha to 150g of milk is exactly 1:50, the balance point between milky and grassy.

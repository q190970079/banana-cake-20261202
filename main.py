from pathlib import Path

ENTRY = """One-Pound Banana Cake
Moist, fragrant, caramel-golden loaf.
Need 454g (1 lb) each: plain flour; soft butter; sugar; shelled eggs (8-9 medium); peeled very ripe bananas (5-6, black-speckled). Oven 170C/150C fan/340F. Line 2lb loaf tin (21x11cm).
1 Mash bananas to wet puree, tiny lumps ok.
2 Beat butter+sugar 3-4 min till pale/fluffy.
3 Beat eggs in singly, 30 sec each; if curdled add 1 tbsp flour.
4 Fold flour in 3 lots, then banana, till no dry streaks. Don't overmix.
5 Into tin, level. Bake 65-75 min at 170C/150C fan/340F till deep golden/springy; centre skewer clean/moist crumbs, not wet batter.
6 Cool in tin 15 min, turn out, cool 1hr+ before thick slices.
Variations: A Walnut: fold in 100g chopped walnuts, 30g on top. B Cocoa: whisk 30g cocoa into 1/3 batter, marble in tin.
Tips: 1 Moist: ripe bananas; stop once combined, overmixing toughens. 2 Even rise: room-temp eggs/butter trap air; level batter. 3 Flavour: black-speckled bananas smell sweet; pale taste bland.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

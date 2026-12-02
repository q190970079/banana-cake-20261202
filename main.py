"""Write the one-pound banana cake recipe to /output/entry.txt."""

import os

ENTRY = """One-Pound Banana Cake
Oven 170°C/340°F (150°C fan). Line 23x13cm (2lb) loaf tin.
1lb (454g) each: plain flour, soft butter, sugar, shelled eggs (9 large), peeled very ripe bananas (4, black-speckled). Plus 2 tsp baking powder, 1/2 tsp baking soda, 1 tsp salt, 2 tsp vanilla.
1. Beat butter+sugar 3-4 min until pale, fluffy. Whisk flour+leaveners+salt. Mash bananas soft.
2. Beat eggs in one by one, 30 sec each, scraping bowl. Add vanilla, then banana.
3. Fold dry mix in 3 additions, just until no dry flour shows. Fill tin, level top.
4. Bake 55-65 min until caramel-golden; skewer shows moist crumbs, not wet batter. Foil at 40 min if browning fast.
5. Cool 15 min in tin, then on rack. Slice after 1 hour: moist, tender crumb.
Variations: A) Brown butter; fold in 100g walnuts. B) 1 tsp cinnamon + 120g chocolate chunks.
Tips: Moist crumb: banana late, stop mixing early. Even rise: room-temp butter/eggs, fresh leaveners, gentle folds. Banana flavour: fragrant bananas; salt+vanilla lift it."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

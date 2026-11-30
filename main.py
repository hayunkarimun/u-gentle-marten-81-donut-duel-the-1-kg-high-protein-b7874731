"""High-Protein Ring: airy egg-white vanilla-bean donuts.

Writes the complete recipe for 1 kg of high-protein flour to
/output/entry.txt (or output/entry.txt when /output is absent).
Standard library only; no network, no secrets.
"""

import os

RECIPE = (
    "High-Protein Ring: airy egg-white vanilla-bean donuts. "
    "For 1 kg high-protein flour: 14 g dry yeast, 140 g granulated sugar, "
    "16 g fine sea salt, 350 ml warm milk (38°C), 320 g egg whites, "
    "80 g melted butter, 2 vanilla beans, scraped. "
    "Bloom yeast in the warm milk with 1 tbsp sugar, 8 minutes, until foamy. "
    "Whisk in egg whites and vanilla seeds. Stir into flour, salt and remaining sugar, "
    "then knead 10 minutes. Add butter, knead 6 minutes until glossy. "
    "Proof 90 minutes at 30°C until tripled in size. "
    "Roll 2 cm thick, cut 8 cm rings, rest 25 minutes. "
    "Fry at 175-180°C, 70 seconds per side, until amber; drain. "
    "Glazes: (1) vanilla-bean icing \u2014 160 g powdered sugar, 4 tbsp cream, bean seeds; "
    "(2) brown-butter crumble \u2014 90 g crushed shortbread, 1 tsp vanilla extract, pinch of salt. "
    "Tips: let oil return to 175°C between batches so they stay crisp, never greasy; "
    "proof cut rings until they jiggle, so they rise fully; "
    "keep in a sealed tin with a bread slice, so they stay soft for two days."
)


def main() -> None:
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

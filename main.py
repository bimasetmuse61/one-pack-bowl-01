"""One Pack, One Seriously Upgraded Bowl: a complete recipe upgrading one
single pack of instant noodles.

Writes the recipe to /output/entry.txt. Fully deterministic: the same text
is written on every run, using only the standard library.
"""

import os

ENTRY = (
    "One pack instant noodles.\n"
    "\n"
    "BROTH: 400 ml water, sachet, 1 tsp miso, 1 tsp sesame oil, 1 tsp "
    "vinegar, 1 tsp soy sauce, 1/2 tsp chilli crisp. PROTEIN: 60 g sliced "
    "chicken thigh. VEG: 40 g spinach, 30 g spring onion, 20 g carrot, "
    "1 garlic clove. EGG: 1 egg, soft-boiled 6 min, halved. TOPPINGS: "
    "1 tsp sesame seeds, 1 tsp fried shallots, 1 lime wedge.\n"
    "\n"
    "Boil the water on high; add noodles, cook 2 min, stirring often. Medium: "
    "add sachet, garlic, chicken; simmer 3 min. Stir in spinach and "
    "carrot 30 sec. Off heat, stir in miso, oil, vinegar, soy, chilli "
    "crisp. Bowl up; top with egg, spring onion, sesame, shallots, lime.\n"
    "\n"
    "VARIATIONS: 1) Breakfast: 60 g smoked sausage instead of chicken, "
    "egg poached. 2) Green: 1 tsp peanut butter for miso, plus 40 g "
    "frozen peas.\n"
    "\n"
    "TIPS: 1) Cook noodles in the serving water: starch thickens the "
    "broth. 2) Miso and vinegar go in off heat, so they stay bright and "
    "punchy. 3) Pre-warm a wide bowl; eat within 5 minutes, before "
    "noodles go soggy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a complete single-pack instant noodle upgrade recipe to
/output/entry.txt. Standard library only, fully deterministic.
"""

import os

ENTRY = """MISO PRAWN BOWL
1 pack instant noodles + sachet.
Broth boost: 1 tsp miso, 1 tsp peanut butter, 1 tsp rice vinegar, 1 tsp chilli crisp, 1 tsp sesame oil.
Protein: 8 frozen prawns (80 g), thawed.
Vegetables: 60 g peas, 1 small carrot (50 g) in matchsticks, 2 spring onions, sliced.
Egg: 1 medium. Toppings: 1 tsp sesame seeds, extra chilli crisp, 1 lime wedge.
1. Boil 500 ml water on high. Add egg, boil 6.5 min, lift out, cool, peel, halve.
2. Keep boiling. Whisk in miso and peanut butter, add sachet and noodles. Cook 3 min, medium-high.
3. With 1 min left add prawns, peas and carrot; cook till prawns pink.
4. Off heat, stir in vinegar, chilli crisp and sesame oil. Bowl up, top with egg, spring onions, sesame, lime; squeeze over.
Variations: (1) Swap prawns for 80 g drained tuna at step 4. (2) Swap veg for 60 g cabbage and bean sprouts at step 3.
Tips: (1) Never overcook the noodles - they go soggy. (2) Add vinegar and oil off the heat. (3) Eat at once; noodles drink broth fast."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

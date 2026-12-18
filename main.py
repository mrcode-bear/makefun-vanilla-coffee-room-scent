"""Luxury vanilla-coffee room scent recipe, kitchen ingredients only.

Revision: simmer-pot format keeps it room-only with no solvents, and
the re-simmer note makes one batch last two evenings.
"""

import os

TEXT = (
    "Vanilla-Coffee Room Scent (simmer pot, room use only)\n"
    "Ingredients: 500ml water; 2 tbsp whole coffee beans, lightly "
    "crushed; 1 tsp vanilla extract; 1 cinnamon stick; 2 strips orange "
    "peel; 1 tsp brown sugar.\n"
    "Method: 1) Add everything to a small saucepan. 2) Bring just to a "
    "simmer, then keep on the lowest heat 20-30 minutes, topping up the "
    "water so it never boils dry. 3) Turn off and let the steam drift "
    "through the room; refrigerate the mix and re-simmer once the next "
    "day, then compost the solids.\n"
    "Scent: warm vanilla latte with orange and cinnamon, cozy rather "
    "than sweet.\n"
    "Safety: room scent only, do not apply to skin, and never leave a "
    "simmering pan unattended."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

"""Santal 33 kitchen-table formula: assemble the entry text and emit it.
Recipe lives in small data tables so the 100 g total is checkable."""
import os

TITLE = "Santal 33 at the Kitchen Table (100 g batch)"
NEEDS = (
    "You need a 0.1 g scale, a clean glass bottle and "
    "skin-safe fragrance oils/accords:"
)

# (name, grams) -- heaviest first, mirroring the weighing order.
# Nine rows total: the alcohol plus the eight fragrance ingredients
# that step 1 weighs in before the alcohol goes on top.
FORMULA = [
    ("Perfumer's alcohol", 79),
    ("Sandalwood oil", 7),
    ("Cedarwood oil", 4),
    ("Ambroxan, 10% solution", 3),
    ("Iris accord", 2),
    ("Papyrus (cypriol) oil", 2),
    ("Cardamom oil", 1),
    ("Leather accord", 1),
    ("Violet leaf accord", 1),
]

PROFILE = (
    "Total: 100 g. Creamy sandalwood leads; powdery iris and dry "
    "papyrus fill the middle; leather whispers below; cardamom and "
    "violet sparkle on top."
)

STEPS = [
    "Weigh the eight fragrance ingredients into the bottle, heaviest first.",
    "Swirl 1 minute, add the alcohol, cap and shake 30 seconds.",
    "Macerate in a dark, cool cupboard 4 weeks: shake once a day the "
    "first week, then leave it alone.",
    "Cure 2 more weeks (6 weeks total), then decant into a spray "
    "bottle, leaving any sediment behind.",
]

SAFETY = (
    "Patch test first: spray a little on your inner elbow and wait "
    "24 hours before wider use. Stop if it itches or reddens; keep "
    "off broken skin, away from eyes and flames."
)


def build_entry() -> str:
    assert sum(grams for _, grams in FORMULA) == 100
    lines = [TITLE, "", NEEDS]
    lines += [f"{name} {grams} g" for name, grams in FORMULA]
    lines += [PROFILE, ""]
    lines += [f"{i}. {step}" for i, step in enumerate(STEPS, 1)]
    lines += ["", SAFETY]
    return "\n".join(lines) + "\n"


def main() -> None:
    entry = build_entry()
    assert len(entry) <= 1000, len(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry, end="")


if __name__ == "__main__":
    main()

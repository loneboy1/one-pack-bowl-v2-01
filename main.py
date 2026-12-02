#!/usr/bin/env python3
"""One-pack upgrade: Gochujang Butter Beef Bowl.

One 85 g pack of instant noodles, rebuilt into a bowl worth sitting down
for. The lift comes from method rather than a pile of extras: gochujang
fried briefly in butter becomes the broth base, thin sirloin gets a fast
hot sear, and the vegetables are timed to the noodle's last minutes, with a
jammy 6.5-minute egg on top.

Nothing here is hand-typed twice: the protein and energy printed at the
bottom of the recipe are summed from the table below, so the numbers in
the finished entry always match the weights that produce them.

Run: python3 main.py
Writes: output/entry.txt (the complete recipe, under 1000 characters)
"""

from pathlib import Path

# label, grams in one bowl, protein per 100 g, energy per 100 g.
# Figures are ordinary pantry averages for each named ingredient.
PANTRY = [
    ("instant noodles", 85, 8.5, 430),
    ("beef sirloin, thin-sliced", 120, 22.5, 150),
    ("large egg", 50, 12.6, 143),
    ("mushrooms", 60, 2.5, 20),
    ("bok choy", 40, 1.2, 12),
    ("butter", 15, 0.8, 717),
    ("gochujang", 15, 2.0, 200),
    ("honey", 5, 0.3, 304),
    ("soy sauce", 5, 5.0, 60),
    ("rice vinegar", 5, 0.0, 20),
    ("sesame seeds", 3, 18.0, 573),
    ("spring onion", 10, 1.8, 32),
]

WATER_ML = 400
EGG_MINUTES = 6.5
ICE_MINUTES = 2


def totals(rows):
    """Sum protein (g) and energy (kcal) for one bowl from the table."""
    protein = sum(grams * p / 100 for _, grams, p, _ in rows)
    energy = sum(grams * k / 100 for _, grams, _, k in rows)
    return protein, energy


def shopping_line():
    return (
        "One 85 g noodle pack with its sachet; 15 g gochujang, 15 g butter, "
        "5 ml soy, 5 ml rice vinegar, 5 g honey; 120 g sirloin, 60 g "
        "mushrooms, 40 g bok choy, 1 egg; spring onion, sesame, chilli flakes."
    )


def method_lines():
    return [
        "Start with the egg: boil it 6.5 minutes, then 2 minutes in iced "
        "water, peel and halve it so the yolk stays jammy.",
        "Sear the thin-sliced sirloin a minute on each side over high heat, "
        "rest it a minute, then slice.",
        "Melt the butter, fry the gochujang in it for 30 seconds, then pour "
        "in 400 ml water with the seasoning sachet, soy sauce, rice vinegar "
        "and honey. Simmer gently, never a hard boil.",
        "Add the mushrooms for a minute, the noodle block for 2 minutes, "
        "and the bok choy for the final 30 seconds.",
        "Lift the noodles into a bowl, ladle the broth over, lay the beef "
        "and egg on top, and finish with spring onion, sesame and chilli "
        "flakes. Serve at once.",
    ]


def build_entry():
    protein, energy = totals(PANTRY)
    head = "One pack, seriously upgraded: Gochujang Butter Beef Bowl."
    foot = f"Per bowl: about {protein:.0f} g protein, about {energy:.0f} kcal."
    parts = [head, shopping_line(), " ".join(method_lines()), foot]
    return "\n\n".join(parts), protein, energy


def main():
    text, protein, energy = build_entry()

    print("== Gochujang Butter Beef Bowl — recomputed from the weights ==")
    for label, grams, p, k in PANTRY:
        print(f"  {label}: {grams} g -> "
              f"{grams * p / 100:.2f} g protein, {grams * k / 100:.1f} kcal")
    print(f"  water: {WATER_ML} ml -> 0 g protein, 0 kcal")
    print(f"Total protein: {protein:.1f} g")
    print(f"Total energy: {energy:.1f} kcal")
    print(f"Entry length: {len(text)} chars")

    assert abs(protein - 43.9) < 0.1, f"protein {protein:.2f}"
    assert abs(energy - 811) < 1.0, f"energy {energy:.1f}"
    assert 700 < len(text) < 1000, f"entry is {len(text)} chars"
    assert f"about {protein:.0f} g protein" in text
    assert f"about {energy:.0f} kcal" in text

    out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(text + "\n", encoding="utf-8")
    assert entry_path.read_text(encoding="utf-8") == text + "\n"
    print(f"All checks passed — entry written to {entry_path}")


if __name__ == "__main__":
    main()

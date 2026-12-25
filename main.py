#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: a beginner's inspired-by perfume recipe.

Writes one recipe text (<= 1000 characters) to /output/entry.txt.
Deterministic: no input, no network, no clock. The gram amounts live in
INGREDIENTS and are summed in code, so the 100 g batch total is checked
on every run rather than merely claimed in the prose.
"""

import os

# (name as printed, grams) -- 82 g carrier + 18 g scent = 100 g batch.
INGREDIENTS = [
    ("perfumer's alcohol", 82.0),
    ("sandalwood oil", 6.0),
    ("cedarwood oil", 3.0),
    ("iris fragrance oil", 2.5),
    ("leather fragrance oil", 2.0),
    ("papyrus oil", 1.5),
    ("violet fragrance oil", 1.0),
    ("cardamom oil", 1.0),
    ("ambroxan", 1.0),
]

# The eight publicly known Santal 33 notes this recipe must cover.
NOTES = [
    "sandalwood", "cardamom", "iris", "violet",
    "ambrox", "leather", "papyrus", "cedar",
]


def build_entry() -> str:
    total = sum(grams for _name, grams in INGREDIENTS)
    assert abs(total - 100.0) < 1e-9, f"batch must total 100 g, got {total}"
    weigh = "; ".join(f"{name} {grams:.1f} g" for name, grams in INGREDIENTS)
    text = (
        "Santal 33 at the Kitchen Table (100 g inspired-by batch)\n"
        "Creamy sandalwood and iris over a dry leather-cedar base.\n"
        "Need: precise gram scale, glass bottle, funnel, coffee filter.\n"
        f"Weigh: {weigh}. Total 100.0 g (18% scent).\n"
        "1) Add ambroxan to the alcohol; swirl until clear "
        "(brief warm-water bath if needed).\n"
        "2) Add sandalwood, cedar, papyrus, leather, iris, violet, "
        "cardamom last; cap, shake 1 minute.\n"
        "3) Macerate cool and dark 4 weeks minimum (6 for smoother "
        "iris/leather): shake daily in week 1, then weekly; test on a "
        "paper strip weekly.\n"
        "4) Chill 24 hours, coffee-filter into a clean spray bottle, "
        "rest 48 hours.\n"
        "Safety: patch-test one spray inside the elbow, wait 24 hours, "
        "stop if red or itchy. Avoid eyes, broken skin and flames; keep "
        "from children; obey each oil's skin-use limit."
    )
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "entry must not be only white space"
    return text


def main() -> None:
    text = build_entry()
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Local runs without a writable /output fall back beside the script.
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()

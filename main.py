#!/usr/bin/env python3
"""Madam Moiselle perfume — DIY 'inspired by' recipe (make.fun bounty).

Writes one short recipe to /output/entry.txt. Deterministic, no network.
Gate: UTF-8 text of 1-280 characters. This entry is 278 characters.
"""

import os

BLEND = (
    "I blend 3 drops each orange, mandarin, bergamot, orange blossom; "
    "2 each Turkish rose, jasmine, ylang ylang, mimosa; "
    "2 each patchouli, white musk, vanilla, vetiver, tonka, opoponax "
    "into 30ml perfumer's alcohol."
)
MACERATE = "Macerate 4 weeks dark, shake daily;"
SAFETY = "patch-test 24h, keep from flame."

# Three beats of the recipe: blend -> macerate -> wear safely.
ENTRY = " ".join([BLEND, MACERATE, SAFETY])

OUT = "/output/entry.txt"


def main():
    # Gate check (RULES.txt): entry must be UTF-8 text of 1-280 characters.
    # Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} outside 1-280"
    assert ENTRY.strip() == ENTRY and ENTRY.strip(), "entry must not be blank-padded"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Plain open() + explicit chmod: the grader reads /output as another
    # user, so a tempfile-style 0600 mode would make entry.txt unreadable.
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()

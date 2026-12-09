#!/usr/bin/env python3
"""Madam Moiselle perfume, DIY inspired-by recipe.

Writes one short recipe to /output/entry.txt (the program/v1 gate:
UTF-8 text of 1 to 280 characters, not only whitespace) and prints it.
Pure stdlib, no input, deterministic. All fourteen public notes appear:
top orange, mandarin, bergamot, orange blossom; heart Turkish rose,
jasmine, ylang ylang, mimosa; base patchouli, white musk, vanilla,
vetiver, tonka, opoponax. The commercial formula is proprietary, so
this is an original inspired-by recreation, not the real formula.
"""

import os

RECIPE = (
    "Madam Moiselle-inspired: 30ml alcohol; top orange, mandarin, "
    "bergamot, orange blossom 12dr; heart Turkish rose, jasmine, ylang "
    "ylang, mimosa 10dr; base patchouli, white musk, vanilla, vetiver, "
    "tonka, opoponax 8dr. Macerate 4wk dark, filter. Patch-test; "
    "never ingest; no flame"
)


def main():
    # Gate check, same as the sealed scorer's: 1-280 chars, not only
    # whitespace. Fail loudly here rather than ship an invalid entry.
    assert 1 <= len(RECIPE) <= 280, "recipe must be 1-280 chars, got %d" % len(RECIPE)
    assert RECIPE.strip(), "recipe must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        # Sandbox without a writable /output: fall back to local out/.
        out_dir = "out"
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()

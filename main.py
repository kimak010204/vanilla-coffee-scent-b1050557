#!/usr/bin/env python3
"""Write a luxury vanilla coffee room-scent recipe.

The recipe is a stovetop simmer pot: cracked coffee beans and
coconut flakes are toasted first so the room smells like a
patisserie, then everything simmers gently in water with
vanilla, cocoa, orange peel, star anise, and a pinch of salt.
It is a room scent only and must never be applied to skin.

Running this program writes the recipe as one block of text to
entry.txt inside the directory named by MAKEFUN_OUTPUT_DIR, or
to /output/entry.txt when that variable is unset. The folder
is created if needed. The output is deterministic, uses no
network, and is never written into this repository itself.
"""

import os
from pathlib import Path

# The recipe: 595 characters, inside the 1-to-800 gate.
ENTRY = (
    "Toasted Velvet Simmer: 600 ml water, 2 tbsp whole coffee beans "
    "lightly cracked, 1 tsp vanilla extract, 1/2 vanilla pod split, "
    "2 tsp coconut flakes, 1 tsp cocoa powder, 2 strips orange peel, "
    "1 star anise, pinch of salt. 1) Toast beans and coconut in a dry "
    "pan 2 minutes. 2) Add water and everything else; simmer on the "
    "lowest heat 15 minutes, never boiling. 3) Rest uncovered in the "
    "room 30 minutes; top up with 100 ml hot water to revive. Room "
    "scent only; never apply to skin. Silky vanilla and toasted "
    "coconut wrap the coffee in plush patisserie warmth, lifted by "
    "orange and a whisper of anise."
)


def entry_file() -> Path:
    """Resolve the entry.txt path for this environment."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(chosen) if chosen else Path("/output")
    return folder / "entry.txt"


def main() -> None:
    """Write the recipe text as UTF-8 with a trailing newline."""
    assert 1 <= len(ENTRY) <= 800 and ENTRY.strip()
    target = entry_file()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Byte-explicit write keeps every run identical.
    target.write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()

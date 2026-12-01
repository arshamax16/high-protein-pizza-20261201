#!/usr/bin/env python3
"""Write the winning 1 kg high-protein pizza pitch to entry.txt.

The pitch is a single fixed string (454 characters, inside the 1-600 gate).
The program writes it verbatim, with no trailing newline, to ``entry.txt`` inside the output directory named by the
MAKEFUN_OUTPUT_DIR environment variable (``/output`` when unset).
"""

import os
import sys

PITCH = (
    "A kilo of pizza with 160 g of protein sounds like a trick until you see "
    "the build: 400 g of ground chicken and one egg pressed into a base, "
    "passata, 150 g of low-fat mozzarella, 150 g of chicken breast and "
    "peppers \u2014 all from the supermarket, all in one tray, 25 minutes at "
    "220 \u00b0C. The crust crisps, the cheese blisters, the slices hold "
    "together, and you eat a whole pizza that eats like dinner, not a dare. "
    "No powder. No compromise. Just pizza, upgraded."
)


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def run():
    if not 1 <= len(PITCH) <= 600:
        print(f"entry is {len(PITCH)} chars, outside the 1-600 gate", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(PITCH)
    return 0


if __name__ == "__main__":
    sys.exit(run())

#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch (1-600 chars) to /output/entry.txt.
"""
import os

ENTRY = (
    "A kilo of pizza, 120 g of protein, zero regret: a Greek-yogurt-and-egg-white "
    "dough, a double layer of low-fat mozzarella, 300 g of shredded chicken "
    "breast and a smear of cottage-cheese sauce, baked 15 minutes in a home "
    "oven until the crust is golden and the cheese pulls. One tray, four "
    "slices, no protein powder, no sad diet food - just pizza that eats like "
    "a cheat meal and counts like a gym meal. Bake it tonight; your macros "
    "will think you cheated."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

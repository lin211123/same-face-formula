"""One Formula, Same Face: A Reusable AI Image Recipe.

Writes one reusable image formula, at most 1000 characters, to
/output/entry.txt. It must lock face, style and light at once,
carry a fill-in template, show the same character in three
scenes, and end with a drift checklist. The lock block is pasted
verbatim every time; only the bracketed slots change. A fixed
seed plus one unmistakable marker (the silver streak) does the
heavy lifting for likeness across scenes.
"""

import os

ENTRY = """LOCK (paste verbatim): Mara Voss, 34, oval face, mole on left cheek, amber eyes, dark bob with one silver streak, scar through right brow. Style: warm 35mm film still, soft grain. Light: low window light from camera-left, teal shadows, amber skin.
TEMPLATE: [LOCK], wearing [outfit], [action] in [place], [mood], same face, same mole, same silver streak --seed 4217 --ar 4:5
SCENES: 1) yellow raincoat, buying oranges at a dawn market, laughing. 2) black suit, presenting in a glass office, calm. 3) wool sweater, reading on a night train, tired smile.
CHECK: mole still left cheek? silver streak visible? light still camera-left? teal/amber palette held? age reads 34, not 24? Any 'no': reroll same seed before changing a word. Never add: beauty filter, younger, symmetrical face."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

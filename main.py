"""Entry for the make.fun 3-ingredient recipe competition.

Writes one line (at most 160 characters) to /output/entry.txt: a
3-ingredient home recipe that tastes expensive, naming the three
ingredients and the one trick that elevates it.

The dish is fondant potatoes. Three of the cheapest things in any
kitchen -- potatoes, salted butter, chicken stock -- become a bistro
side through one piece of patience: thick potato coins seared a full
six minutes untouched in hot butter so a deep, crisp base forms, then
braised-roasted in stock added halfway up, which turns the centers
custardy while the bases stay shatter-crisp. The salted butter and the
stock season the dish, so no fourth ingredient is needed.
"""

import os

# Revisi kecil: urutan sear-lalu-braise ini yang bikin kentang murah terasa mewah.

ENTRY = (
    "Potatoes, salted butter, chicken stock: sear thick coins 6 min "
    "untouched in hot butter, add stock halfway, roast 25 min—"
    "fondant-crisp bases, custardy centers."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

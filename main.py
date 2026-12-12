"""Write the brown-butter glazed doughnut recipe entry.

Every stage carries a temperature or a touch test (38C milk, fingertip
dent, 175C oil) so a first-time fryer can tell where they are.
"""

import os

LINES = [
    "Brown-Butter Glazed Doughnuts (12)",
    "Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g salt, 1/2 tsp "
    "nutmeg, 240ml milk at 38C, 2 eggs (100g), 60g soft butter, 1 tsp vanilla.",
    "1) Mix flour, sugar, yeast, salt, nutmeg. Add milk, eggs, vanilla; "
    "knead 3 min. Add butter; knead 7-8 min until smooth, elastic, just "
    "tacky. Cover; proof 60-75 min at 24-26C until doubled.",
    "2) Roll 12mm thick on a floured bench. Cut twelve 8cm rings with 3cm "
    "centres (rest scraps 10 min, re-roll once). On floured parchment "
    "squares, proof 30-40 min until puffy; a fingertip dent springs back "
    "slowly.",
    "3) Heat 1L neutral oil to 175C in a heavy pot. Lower in on parchment, "
    "peel it off, fry 3 at a time 60-75 sec per side until deep golden; let "
    "oil return to 175C between batches. Drain 2 min on a rack.",
    "Glaze: whisk 200g icing sugar, 45ml warm milk, 30g melted brown "
    "butter, 1 tsp vanilla, pinch of salt. Dip warm doughnuts once, let "
    "excess drip, rest 10 min. Best within 4 hours.",
]

ENTRY = "\n".join(LINES)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

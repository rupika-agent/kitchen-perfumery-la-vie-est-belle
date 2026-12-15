#!/usr/bin/env python3
"""Write the Kitchen Perfumery: La Vie Est Belle inspired-by recipe to
/output/entry.txt.

Why this recipe (candidate comparison / proportion check):
- Candidate A (percent-only formula) was rejected: a first-time blender
  cannot weigh 0.6% of a 10 g batch without a 0.01 g scale, and its
  dilution was stated without the resulting strength.
- Candidate B (drops-only formula) was rejected: the bounty asks for a
  recipe in grams, and drops of viscous absolutes (iris, vanilla) are
  not a fixed weight.
- This entry uses grams on a 0.01 g scale, so every amount is weighable,
  and the numbers are verifiable by hand:
    top:    0.60 + 0.80                     = 1.40 g
    heart:  0.90 + 1.10 + 0.90              = 2.90 g
    base:   1.40 + 1.20 + 0.90 + 0.70       = 4.20 g
    carrier (DPG): 1.50 g
    total concentrate: 1.40 + 2.90 + 4.20 + 1.50 = 10.00 g
  Dilution: 10.00 g concentrate + 40.00 g perfumer's alcohol = 50.00 g
  at 10.00 / 50.00 = 20% strength, a standard Eau de Parfum.
  The iris-praline-vanilla spine carries the La Vie Est Belle character:
  blackcurrant and pear on top, iris + jasmine + orange blossom in the
  heart, praline + vanilla + tonka + patchouli in the base.
"""

import os

ENTRY = """Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe
========================================================

A home-blended Eau de Parfum inspired by the scent of La Vie Est Belle
(Lancôme, 2012): sparkling blackcurrant and pear on top, a powdery iris
heart with jasmine and orange blossom, and a sweet gourmand base of
praline, vanilla, tonka bean and patchouli.

This is an inspired-by home interpretation, NOT the original commercial
formula. Lancôme has never published its formula; the notes below are
the publicly known scent profile, and the proportions are my own
kitchen-perfumery design. Do not label or sell the result as La Vie
Est Belle.

Yield: 50 g (about 50 ml) of Eau de Parfum at 20% strength.
Batch: 10.00 g fragrance concentrate + 40.00 g perfumer's alcohol.

THE FORMULA — fragrance concentrate (10.00 g total)
---------------------------------------------------
TOP NOTES (1.40 g, 14% of concentrate)
  Blackcurrant bud absolute ......... 0.60 g  (6.0%)
  Pear accord (natural) ............. 0.80 g  (8.0%)

HEART NOTES (2.90 g, 29% of concentrate)
  Iris absolute (orris butter) ...... 0.90 g  (9.0%)
  Jasmine absolute .................. 1.10 g  (11.0%)
  Orange blossom absolute ............ 0.90 g  (9.0%)

BASE NOTES (4.20 g, 42% of concentrate)
  Praline accord .................... 1.40 g  (14.0%)
  Vanilla absolute .................. 1.20 g  (12.0%)
  Tonka bean absolute ............... 0.90 g  (9.0%)
  Patchouli essential oil ........... 0.70 g  (7.0%)

CARRIER (1.50 g, 15% of concentrate)
  Dipropylene glycol (DPG) .......... 1.50 g  (15.0%)

Check: 1.40 + 2.90 + 4.20 + 1.50 = 10.00 g.
Dilution: 10.00 g concentrate + 40.00 g perfumer's alcohol = 50.00 g,
20% Eau de Parfum.

WHERE TO BUY (kitchen-perfumery suppliers)
-------------------------------------------
Perfumery suppliers that sell absolutes and accords in 1-5 g sizes
(e.g. Perfumer's Apprentice, Creating Perfume, Pell Wall, Hermitage
Oils). Ask for: blackcurrant bud absolute, pear accord, iris absolute
(or orris butter — warm it gently before weighing, it is solid at room
temperature), jasmine absolute, orange blossom absolute, praline
accord, vanilla absolute, tonka bean absolute, patchouli essential
oil, DPG, and perfumer's alcohol (undenatured ethanol / SDA 40B).
A 0.01 g pocket scale, glass beakers, glass stirring rods, pipettes,
and a 60 ml dark-glass spray bottle are all you need.

MAKING STEPS
-------------
1. Weigh the carrier. Tare a small glass beaker on the 0.01 g scale
   and weigh 1.50 g DPG into it.
2. Dissolve the thick base first. Add the praline accord (1.40 g),
   vanilla absolute (1.20 g) and tonka bean absolute (0.90 g) to the
   DPG. Stir until fully dissolved — vanilla and tonka are thick, so
   warm the beaker in a bowl of warm (not hot) water if they resist.
3. Add the rest of the base. Stir in the patchouli oil (0.70 g).
4. Add the heart. Stir in the iris absolute (0.90 g), jasmine
   absolute (1.10 g) and orange blossom absolute (0.90 g).
5. Add the top last. Stir in the blackcurrant bud absolute (0.60 g)
   and pear accord (0.80 g). Top notes are the most volatile, so they
   go in last to lose as little as possible.
6. Rest the concentrate. Cap the beaker (or transfer to a small dark
   bottle), label it with the date, and rest 24 hours at room
   temperature so the absolutes marry.
7. Dilute. Weigh 40.00 g perfumer's alcohol into a clean beaker, pour
   in the full 10.00 g of rested concentrate, and stir for 2 minutes.
8. Macerate. Pour into the dark-glass spray bottle, cap tightly, and
   store cool and dark for 4-6 weeks, shaking gently once a week. The
   blend is ready when the sharp alcohol edge has softened and the
   iris-praline sweetness lasts 6+ hours on a paper strip.
9. Filter (optional). If any sediment appears, filter through a coffee
   filter into a clean bottle. Label with the name, date and "20% EdP".

SKIN TEST AND SAFETY — READ BEFORE YOU WEAR IT
-----------------------------------------------
- Patch test first: dab one drop of the finished (diluted) perfume on
  the inside of your forearm, leave it 24-48 hours, and do not use it
  if you get redness, itching or a rash. Never patch-test the
  undiluted concentrate on skin.
- Do not apply to broken, irritated or freshly shaved skin, and keep
  away from eyes and mucous membranes. If it gets in your eyes, rinse
  with plenty of water.
- Keep the finished perfume at 20% strength — do not wear the
  concentrate neat. Tonka bean absolute contains coumarin and jasmine
  and patchouli are known sensitisers; the 20% dilution and the small
  amounts in this formula keep them in normal perfumery use levels,
  but anyone with a known fragrance allergy should skip this blend.
- Pregnancy and children: if you are pregnant, breastfeeding, or
  making this for a child, ask a clinician first — this blend is made
  for healthy adults.
- Flammable: perfumer's alcohol is flammable. Keep away from open
  flame, do not spray near heat, and store the bottle upright.
- Storage and shelf life: store cool, dark and capped; use within
  12 months. Discard if the scent turns sour or sharp, or if the
  liquid clouds.

WEARING IT
----------
1-2 sprays on pulse points (wrists, neck). It opens bright and fruity
(blackcurrant, pear), turns powdery-floral within 20 minutes (iris,
jasmine, orange blossom), and settles into the sweet praline-vanilla-
tonka drydown that lasts into the evening. One spray is enough for
close quarters; two for a full day out.
"""

FORMULA_GRAMS = {
    # top
    "blackcurrant bud absolute": 0.60,
    "pear accord": 0.80,
    # heart
    "iris absolute": 0.90,
    "jasmine absolute": 1.10,
    "orange blossom absolute": 0.90,
    # base
    "praline accord": 1.40,
    "vanilla absolute": 1.20,
    "tonka bean absolute": 0.90,
    "patchouli essential oil": 0.70,
    # carrier
    "DPG": 1.50,
}
EXPECTED_CONCENTRATE_G = 10.00
CONCENTRATE_G = 10.00
ALCOHOL_G = 40.00
EXPECTED_STRENGTH = 0.20  # 20% Eau de Parfum


def validate_recipe() -> None:
    """Check the recipe numbers stated in ENTRY before writing it out."""
    total = sum(FORMULA_GRAMS.values())
    if abs(total - EXPECTED_CONCENTRATE_G) > 1e-9:
        raise ValueError(
            f"concentrate total is {total:.2f} g, "
            f"expected {EXPECTED_CONCENTRATE_G:.2f} g"
        )
    strength = CONCENTRATE_G / (CONCENTRATE_G + ALCOHOL_G)
    if abs(strength - EXPECTED_STRENGTH) > 1e-9:
        raise ValueError(
            f"diluted strength is {strength:.1%}, expected "
            f"{EXPECTED_STRENGTH:.0%}"
        )


def build_entry() -> str:
    validate_recipe()
    return ENTRY


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

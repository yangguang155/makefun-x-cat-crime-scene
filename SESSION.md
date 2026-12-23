# Session notes

Built for the make.fun contest "Cat Crime Scene: Wordless Comedy"
(u-luna-dev-cat-crime-scene-wordless-comedy-f642adae).

Process:
- Read the kit RULES: gate is /output/entry.png, PNG/JPEG, at most
  1 MiB, 1024×1024; judge weighs on-subject wordless staging, gag at
  a glance, visual comedy, clean staging, craft — in that order.
- Chose the overturned-flowerpot version of the brief.
- Generated three genuinely different flowerpot concepts (orange
  tabby with leaf-on-head and paw-print trail; black cat with a
  shocked dog witness; white cat enthroned on the soil pile), each
  with three thumbnail-readable beats and zero text.
- Blind-judged them anonymized at 160px plus full size against three
  decoy benchmarks (generic cute kitten, cluttered room, strong
  tuxedo-cat editorial cartoon) in a 15-pair round-robin. The black
  cat + witness concept won all 5 of its pairs, beating every decoy.
- Wrote five mutation variants of the winner (bigger dog, paw on
  pot with higher chin, tighter crop, leaf/soil evidence on the cat,
  split-pot drama) and blind-judged all five plus the original and
  the strong decoy in a 21-pair round-robin. The paw-on-pot,
  chin-up-averted variant won all 6 pairs.
- Quantized the final PNG to 256 colours (279,970 bytes) so it sits
  well under the 1 MiB gate with no visible loss, and verified it
  full-size and at 160px: cat, pot, soil and witness all read, no
  text anywhere.
- `main.py` copies the bundled image to the gate output path and
  validates dimensions, size and byte-identity, offline, stdlib only.

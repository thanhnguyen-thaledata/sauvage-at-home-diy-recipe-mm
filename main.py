import os
from pathlib import Path

ENTRY = (
    "Sauvage-inspired DIY eau de toilette (30.00 ml, 12.0% real aromatics). Use a 1-ml graduated pipette "
    "for neat oils, a 10-ml cylinder for the rest. Top: bergamot FCF oil 1.10 ml. Heart: Sichuan "
    "pepper oil 0.35 ml, lavender oil 0.75 ml, star anise oil 0.20 ml (1.30 ml). Base: ambroxan 10% in "
    "ethanol 7.00 ml plus vanilla absolute 10% in ethanol 5.00 ml (12.00 ml poured = 1.20 ml aromatic + "
    "10.80 ml ethanol). Real aromatics: 3.60 ml (30.6% top, 36.1% heart, 33.3% base). Pour base, then heart, "
    "then bergamot; stir 1 minute, seal, rest 7 days dark, swirling daily. Poured blend: 14.40 ml. Add "
    "15.60 ml perfumer's alcohol (96% ethanol) for 30.00 ml; bottle in amber glass, macerate 21 days "
    "cool/dark, shaking every 2-3 days; rest 48 hours before spraying. Safety: patch-test inner elbow 24 hours; "
    "avoid eyes/broken skin. Ethanol is flammable - no flames/sparks. Ventilate while blending, label "
    "date/ingredients, store sealed, cool, dark, upright, away from children/sunlight."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

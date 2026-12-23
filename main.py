"""Kitchen Perfumery: a Santal 33-inspired DIY formula (make.fun entry).

Writes the judged text to $MAKEFUN_OUTPUT_DIR/entry.txt, default /output.
"""

import os

ENTRY = """Santal 33-Inspired EDP - 10.00 g concentrate
Top: bergamot FCF 0.50 g, cardamom EO 0.35 g, violet leaf absolute 10% in DPG 0.25 g.
Heart: alpha-isomethyl ionone 0.85 g, iris butter 10% in DPG 0.45 g, cypriol EO 0.35 g (papyrus).
Base: Australian sandalwood EO 2.60 g, Sandalore 0.75 g, Ebanol 0.45 g, Atlas cedarwood EO 1.05 g, Iso E Super 1.15 g, Ambroxan 0.55 g, Suederal LT (leather) 0.30 g, Galaxolide 50% 0.40 g.
Dilution: 20% EDP - stir into 40.00 g perfumer's alcohol (50.00 g total).
Method: weigh base, heart, top into amber glass (0.01 g scale); swirl, rest sealed 48 h, add alcohol, macerate cool/dark 3-4 weeks (shake daily week one), chill 24 h, coffee-filter, bottle.
Balance: sandalwood/Sandalore/Ebanol = creamy core; cedar, cypriol, leather keep it dry; cardamom/violet/iris lift it; Iso E Super/Ambroxan add skin-like radiance.
Safety: never wear concentrate undiluted. Patch-test on inner elbow, wait 24-48 h, stop if irritated. Avoid eyes/broken skin, flame; check IFRA/allergen limits before scaling.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

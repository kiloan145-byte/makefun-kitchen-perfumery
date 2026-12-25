"""Kitchen Perfumery: a Santal 33-inspired DIY formula (make.fun entry).

Writes the judged text to $MAKEFUN_OUTPUT_DIR/entry.txt, default /output.
"""

import os

ENTRY = """Kitchen Santal EDP: 10.00g concentrate, 50.00g total
Top 1.20g: cardamom EO 0.45, bergamot FCF 0.45, violet leaf 10% in DPG 0.30.
Heart 1.80g: alpha-isomethyl ionone 0.90, iris butter 10% in DPG 0.50, cypriol (papyrus) 0.40.
Base 7.00g: sandalwood EO 2.80, Iso E Super 1.20, Atlas cedarwood 0.90, Sandalore 0.60, Ambroxan 0.50, Galaxolide 50% 0.40, Ebanol 0.30, Suederal LT (leather) 0.30.
1.20+1.80+7.00=10.00g; +40.00g perfumer's alcohol = 20% EDP.
Method: 0.01g scale; weigh base, heart, top into amber glass, add alcohol, swirl till Ambroxan dissolves. Seal; macerate cool/dark 4 weeks, shake daily week 1. Chill 24h, filter, rest 1 week, bottle.
Balance: sandalwood/Sandalore/Ebanol (3.70g) creamy core; cedar/cypriol/leather dry-smoky; cardamom/violet/iris lift. Too sharp week 2? Next batch cedar -0.20g, sandalwood +0.20g, never by drops.
Safety: patch-test EDP, never concentrate, inner elbow 48h; stop if red/itchy. Check IFRA limits before scaling; keep from eyes, broken skin, flame.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

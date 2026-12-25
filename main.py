"""Kitchen Perfumery: a Santal 33-inspired DIY formula (make.fun entry).

Writes the judged text (997 of 1000 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, default /output.
"""

import os

ENTRY = """Santal 33-inspired EDP: 10.00g concentrate, 50.00g total
Top 1.50g: cardamom EO 0.60, bergamot FCF 0.50, violet leaf 10% DPG 0.40.
Heart 2.30g: alpha-isomethyl ionone 1.10, iris butter 10% DPG 0.70, cypriol (papyrus) 0.50.
Base 6.20g: sandalwood EO 2.70, Iso E Super 1.10, Atlas cedar 0.80, Sandalore 0.60, Ambroxan 0.40, Suederal LT 10% DPG (leather) 0.60.
1.50+2.30+6.20=10.00g (sandalwood accord 3.30g=33%); +40.00g perfumer's alcohol = 20% EDP.
Bench: 0.01g scale, amber glass. Base+heart sealed 48h to marry; add top+alcohol, swirl till Ambroxan clears. Macerate dark 4wk, shake wk1; chill/filter if cloudy, rest 1wk, bottle, label.
Balance: cardamom-violet, powdery iris, creamy sandalwood, dry cedar, papyrus smoke, leather whisper. Next batch, never drops in bottle: too dry, cedar -0.20/sandalwood +0.20.
Safety: patch-test EDP (never concentrate), inner elbow 48h; stop if red/itchy. Check IFRA Cat.4 limits (cypriol/leather); FCF lowers phototoxicity. Avoid sun/eyes/broken skin/flame.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

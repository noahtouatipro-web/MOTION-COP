"""Aquilux « lot de 8 mini-viennoiseries » (DA 2027). Usage : python3 build.py  -> SVG 40 x 60 cm.
Prix : affichettes/_kit-galzin/NOUVEAUX_TARIFS_2026.xlsx (PLU 103026 : 3,90 € ; mini à l'unité 0,55 €)."""
import sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "../../.claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, HEROICA, svg, text, image, badge_fidelite, motif

CH, CR, CJ = C["chocolat_2027"], C["creme_2027"], C["creme_jaune_2027"]
PRIX_E, PRIX_C = "3", "90"
SOIT = ("Soit 0,49€ pièce", "au lieu de 0,55€ !")
W, H = 4000, 6000
CRO, CHO = HERE / "images/croissant-hd.png", HERE / "images/chocolatine-hd.png"

VAGUE = f"M0 3900 C 700 4150, 1500 3620, 2300 3760 S 3500 4050, {W} 3800 V{H} H0 Z"

def minis():
    out, w = [], 1200
    rang1 = [(CRO, 60, 1640, -9), (CHO, 1030, 1720, 6), (CRO, 1830, 1620, 9), (CHO, 2840, 1730, -6)]
    rang2 = [(CHO, 180, 2800, -7), (CRO, 1010, 2760, 10), (CHO, 1990, 2880, 7), (CRO, 2700, 2700, -10)]
    for i, (p, x, y, r) in enumerate(rang1 + rang2):
        k = 1.0 if p == CRO else 0.86
        out.append(image(p, x, y, w * k, w * k * 0.7, 700, rot=r, id=f"mini-{i+1}"))
    return "".join(out)

def build():
    b = [f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/>{motif(W, H, pas=420, trait=6)}</g>']
    b.append(f'<g id="VAGUE"><path d="{VAGUE}" fill="{CH}"/>'
             f'{motif(1900, 900, couleur="#45291E", pas=420, trait=6, x0=2100, y0=5050, marge=-130, id="MOTIF_CHOCOLAT")}'
             f'<rect x="{W-45}" width="45" height="{H}" fill="{CH}"/></g>')
    b.append(f'<g id="PHOTOS">{minis()}</g>')
    b.append('<g id="TEXTES">'
             + text(W/2, 560, "Mini", 520, CH, HEROICA, italic=True, bold=True)
             + text(W/2, 1010, "viennoiseries", 470, CH, HEROICA, italic=True, bold=True)
             + text(W/2, 1330, "PUR BEURRE", 240, CH, spacing=6)
             + text(1250, 4900, "PAR 8", 700, CJ)
             + text(1250, 5170, "4 MINI CROISSANTS", 190, CJ)
             + text(1250, 5390, "+ 4 MINI CHOCOLATINES", 190, CJ)
             + '</g>')
    cx, cy, rx, ry = 3060, 4330, 800, 620
    b.append(f'<g id="PRIX"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#Cuivre2027)" stroke="{CH}" stroke-width="34"/>'
             + text(cx - 330, cy + 330, PRIX_E, 900, CH)
             + text(cx - 110, cy - 20, "€" + PRIX_C, 400, CH, anchor="start")
             + text(cx + 215, cy + 150, SOIT[0], 96, CH, HEROICA, italic=True)
             + text(cx + 215, cy + 265, SOIT[1], 96, CH, HEROICA, italic=True)
             + '</g>')
    b.append(f'<g id="LOGO_MENTIONS">{badge_fidelite(2350, 5250, 1300)}'
             + text(300, H - 70, "Photos non contractuelles", 56, CR, HEROICA, anchor="start", italic=True) + '</g>')
    return svg(W, H, "\n".join(b), "Galzin - Aquilux lot de 8 mini-viennoiseries 40x60")

if __name__ == "__main__":
    f = HERE / "galzin-aquilux-mini-viennoiseries-40x60.svg"
    f.write_text(build(), encoding="utf-8"); print(f)

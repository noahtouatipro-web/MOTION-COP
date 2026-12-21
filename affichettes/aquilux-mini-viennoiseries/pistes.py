"""Aquilux « lot de 8 mini-viennoiseries » : 3 pistes 40 x 60 cm (DA 2027). Usage : python3 pistes.py"""
import math, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "../../.claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, HEROICA, svg, text, image, badge_fidelite, motif

CH, CR, CJ = C["chocolat_2027"], C["creme_2027"], C["creme_jaune_2027"]
W, H = 4000, 6000
CRO, CHO = HERE / "images/croissant-hd.png", HERE / "images/chocolatine-hd.png"
n = [0]

def mini(p, cx, cy, w, rot=0):
    """Photo centrée sur (cx, cy) ; la chocolatine est un peu plus compacte que le croissant."""
    k = 1.0 if p == CRO else 0.86
    n[0] += 1
    return image(p, cx - w * k / 2, cy - w * k * 0.33, w * k, w * k * 0.66, 600, rot=rot, id=f"mini-{n[0]}")

def prix(cx, cy, rx=800):
    k = rx / 800
    return (f'<g id="PRIX"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx*0.775:.0f}" fill="url(#Cuivre2027)" stroke="{CH}" stroke-width="{34*k:.0f}"/>'
            + text(cx - 330*k, cy + 330*k, "3", 900*k, CH)
            + text(cx - 110*k, cy - 20*k, "€90", 400*k, CH, anchor="start")
            + text(cx + 215*k, cy + 150*k, "Soit 0,49€ pièce", 96*k, CH, HEROICA, italic=True)
            + text(cx + 215*k, cy + 265*k, "au lieu de 0,55€ !", 96*k, CH, HEROICA, italic=True) + '</g>')

def mention(fill=CR):
    return text(300, H - 70, "Photos non contractuelles", 56, fill, HEROICA, anchor="start", italic=True)

def slab(x, y, t, s, fill, anchor="middle"):
    return text(x, y, t, s, fill, HEROICA, anchor=anchor, italic=True, bold=True)

def piste_a():
    """Blocs miroirs comme le panneau croissant / chocolatine : un bloc par produit, l'ovale à cheval sur la vague."""
    vague = f"M0 2950 C 800 3300, 1500 2750, 2300 2900 S 3500 3200, {W} 2950 V{H} H0 Z"
    b = [f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/>{motif(W, 3300, pas=420, trait=6)}</g>',
         f'<g id="VAGUE"><path d="{vague}" fill="{CH}"/></g>', '<g id="PHOTOS">',
         mini(CRO, 1500, 1050, 1500, -8), mini(CRO, 780, 1500, 1500, 6), mini(CRO, 1750, 1900, 1500, 10), mini(CRO, 850, 2350, 1500, -5),
         mini(CHO, 2500, 3900, 1500, 6), mini(CHO, 3250, 4350, 1500, -8), mini(CHO, 2650, 4720, 1500, -4), mini(CHO, 3200, 5200, 1500, 8),
         '</g><g id="TEXTES">',
         slab(3780, 620, "Mini", 400, CH, "end"), slab(3780, 1010, "croissants", 400, CH, "end"),
         text(3780, 1290, "PUR BEURRE", 210, CH, anchor="end"), text(3780, 1900, "x4", 520, CH, anchor="end"),
         slab(280, 3950, "Mini", 400, CR, "start"), slab(280, 4340, "chocolatines", 330, CR, "start"),
         text(280, 4620, "PUR BEURRE", 210, CR, anchor="start"), text(280, 5230, "x4", 520, CJ, anchor="start"),
         text(1000, 5230, "= LE LOT DE 8", 210, CJ, anchor="start"),
         '</g>', prix(2950, 2900, 820),
         f'<g id="LOGO_MENTIONS">{badge_fidelite(280, 5430, 1150)}{mention()}</g>']
    return "\n".join(b)

def piste_b():
    """Tout chocolat : les 8 minis en couronne autour du prix."""
    cx, cy, r = 2000, 3200, 1330
    b = [f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CH}"/>{motif(W, H, couleur="#45291E", pas=420, trait=6)}</g>',
         f'<g id="BANDEAU"><rect y="4950" width="{W}" height="780" fill="{CR}"/></g>', '<g id="PHOTOS">']
    for i in range(8):
        a = math.radians(i * 45 - 90)
        b.append(mini(CRO if i % 2 == 0 else CHO, cx + r * math.cos(a), cy + r * 1.02 * math.sin(a), 1120, (i * 45) % 180 - 90 if i % 4 else 0))
    b += ['</g><g id="TEXTES">',
          slab(W/2, 560, "Mini viennoiseries", 400, CR), text(W/2, 900, "PUR BEURRE", 230, CJ, spacing=8),
          text(W/2, 1190, "4 MINI CROISSANTS + 4 MINI CHOCOLATINES", 150, CR, spacing=4),
          text(W/2, 5560, "LE LOT DE 8", 600, CH),
          '</g>', prix(cx, cy, 700), f'<g id="LOGO_MENTIONS">{mention()}</g>']
    return "\n".join(b)

def piste_c():
    """Typo en vedette : « 8 MINIS » géant, les minis en cascade, bandeau plat et ovale à cheval."""
    vague = f"M0 0 H{W} V1650 C 3300 1950, 2500 1500, 1700 1700 S 500 1950, 0 1700 Z"
    b = [f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/>{motif(W, H, pas=420, trait=6)}</g>',
         f'<g id="VAGUE"><path d="{vague}" fill="{CH}"/><rect y="4700" width="{W}" height="900" fill="{CH}"/>'
         f'<rect y="{H-130}" width="{W}" height="130" fill="{CH}"/></g>', '<g id="PHOTOS">']
    pts = [(CRO, 700, 2950, 9), (CHO, 1650, 2800, -6), (CRO, 2550, 2950, -9), (CHO, 3400, 2820, 7),
           (CHO, 600, 3980, -7), (CRO, 1500, 3880, -10), (CHO, 2450, 4030, 6), (CRO, 3300, 3900, 10)]
    b += [mini(p, x, y, 1250, r) for p, x, y, r in pts]
    b += ['</g><g id="TEXTES">',
          text(W/2, 400, "LE LOT DE", 250, CR, spacing=30), text(W/2, 1290, "8 MINIS", 880, CJ),
          slab(W/2, 2230, "viennoiseries pur beurre", 250, CH),
          text(300, 5080, "4 MINI CROISSANTS", 220, CJ, anchor="start"),
          text(300, 5380, "+ 4 MINI CHOCOLATINES", 220, CJ, anchor="start"),
          '</g>', prix(3080, 5000, 780), f'<g id="LOGO_MENTIONS">{mention()}</g>']
    return "\n".join(b)

if __name__ == "__main__":
    for nom, f in (("a-miroir", piste_a), ("b-couronne", piste_b), ("c-typo", piste_c)):
        p = HERE / f"galzin-aquilux-mini-viennoiseries-40x60-piste-{nom}.svg"
        p.write_text(svg(W, H, f(), f"Galzin - Aquilux lot de 8 minis - piste {nom}"), encoding="utf-8"); print(p.name)

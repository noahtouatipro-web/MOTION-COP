"""Aquilux « lot de 8 mini-viennoiseries » : 3 pistes 40 x 60 cm (DA 2027). Usage : python3 pistes.py"""
import math, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "../../.claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, HEROICA, svg, text, image, badge_fidelite, motif, plus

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

def grappe(p, cx, cy, w):
    """4 minis rangés 2 x 2, légèrement superposés."""
    pos = [(-0.44, -0.33, -7), (0.44, -0.38, 6), (-0.38, 0.33, 5), (0.46, 0.28, -8)]
    return "".join(mini(p, cx + dx * w, cy + dy * w, w, r) for dx, dy, r in pos)

def piste_a():
    """L'addition : 4 mini croissants + 4 mini chocolatines = le lot de 8. Les minis jouent avec les gros « 4 »."""
    vague = f"M0 2500 C 800 2800, 1500 2300, 2300 2440 S 3500 2700, {W} 2480 V4950 H0 Z"
    b = [f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/>{motif(W, H, pas=420, trait=6)}</g>',
         f'<g id="VAGUE"><path d="{vague}" fill="{CH}"/><rect y="{H-130}" width="{W}" height="130" fill="{CH}"/></g>',
         '<g id="CHIFFRES">', text(1050, 1560, "4", 1600, CH), text(2850, 4400, "4", 1500, CJ), '</g>',
         '<g id="PHOTOS">',
         mini(CRO, 3620, 330, 900, 24),        # s'échappe par le coin
         mini(CRO, 1560, 470, 1050, -16),      # perché sur le 4
         mini(CRO, 560, 1640, 1150, 14),       # adossé au pied du 4
         mini(CRO, 1950, 2020, 1500, -7),      # le grand, qui plonge dans la vague
         mini(CHO, 330, 2880, 1050, -18),      # à cheval sur la vague
         mini(CHO, 2200, 3400, 1150, 14),      # perchée sur le 4
         mini(CHO, 3520, 3900, 1100, -13),     # adossée au 4
         mini(CHO, 1950, 4560, 1450, 7),       # la grande, devant
         '</g><g id="TEXTES">',
         slab(2950, 1010, "mini", 290, CH), slab(2950, 1320, "croissants", 290, CH),
         text(2950, 1580, "PUR BEURRE", 170, CH, spacing=4),
         slab(1050, 3420, "mini", 250, CR), slab(1050, 3700, "chocolatines", 250, CR),
         text(1050, 3950, "PUR BEURRE", 170, CJ, spacing=4),
         text(300, 5330, "LE LOT DE 8", 350, CH, anchor="start"),
         '</g>',
         f'<g id="PLUS"><circle cx="3300" cy="2560" r="250" fill="url(#Cuivre2027)" stroke="{CH}" stroke-width="30"/>{plus(3300, 2560, 280, CH)}</g>',
         prix(3080, 5130, 760),
         f'<g id="LOGO_MENTIONS">{badge_fidelite(300, 5440, 950)}{mention()}</g>']
    return "\n".join(b)

def piste_b():
    """Tout chocolat : les 8 minis en couronne sur une assiette crème, le prix au centre."""
    cx, cy, r, ra = 2000, 2980, 1270, 1540
    b = [f'<defs><clipPath id="CLIP_ASSIETTE"><circle cx="{cx}" cy="{cy}" r="{ra}"/></clipPath></defs>',
         f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CH}"/>{motif(W, H, couleur="#45291E", pas=420, trait=6)}</g>',
         f'<g id="ASSIETTE"><circle cx="{cx}" cy="{cy}" r="{ra + 45}" fill="url(#Cuivre2027)"/><circle cx="{cx}" cy="{cy}" r="{ra}" fill="{CR}"/>'
         f'<g clip-path="url(#CLIP_ASSIETTE)">{motif(2*ra, 2*ra, pas=380, trait=6, x0=cx-ra, y0=cy-ra, id="MOTIF_ASSIETTE")}</g></g>',
         '<g id="PHOTOS">']
    for i in range(8):
        a = math.radians(i * 45 - 90)
        b.append(mini(CRO if i % 2 == 0 else CHO, cx + r * math.cos(a), cy + r * 1.06 * math.sin(a), 1160, round(24 * math.sin(2 * math.radians(i * 45)))))
    b += ['</g><g id="TEXTES">',
          slab(W/2, 480, "Mini viennoiseries", 340, CR), text(W/2, 800, "PUR BEURRE", 210, CJ, spacing=8),
          text(W/2, 5400, "LE LOT DE 8", 600, CJ),
          text(W/2, 5670, "4 MINI CROISSANTS + 4 MINI CHOCOLATINES", 150, CR, spacing=4),
          '</g>', prix(cx, cy, 760), f'<g id="LOGO_MENTIONS">{mention()}</g>']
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

def piste_d():
    """La cascade : tout le texte à gauche, les 8 minis qui dégringolent à droite, de plus en plus gros."""
    vague = f"M0 4520 C 800 4270, 1600 4760, 2400 4560 S 3500 4320, {W} 4520 V{H} H0 Z"
    chute = [(CRO, 3350, 330, 680, 32), (CHO, 2950, 880, 800, -24), (CRO, 3420, 1450, 900, 38), (CHO, 2780, 2050, 1020, -16),
             (CRO, 3330, 2700, 1150, 22), (CHO, 2760, 3350, 1280, -20), (CRO, 3250, 3980, 1400, 12), (CHO, 2800, 4680, 1550, -8)]
    b = [f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/>{motif(W, H, pas=420, trait=6)}</g>',
         f'<g id="VAGUE"><path d="{vague}" fill="{CH}"/></g>',
         '<g id="PHOTOS">' + "".join(mini(*m) for m in chute) + '</g>',
         '<g id="TEXTES">',
         slab(280, 640, "Mini", 500, CH, "start"), slab(280, 1030, "viennoiseries", 275, CH, "start"),
         text(280, 1330, "PUR BEURRE", 210, CH, anchor="start", spacing=4),
         text(280, 2330, "LE LOT", 560, CH, anchor="start"), text(280, 2900, "DE 8", 560, CH, anchor="start"),
         text(280, 3280, "4 MINI CROISSANTS", 175, CH, anchor="start"),
         text(280, 3510, "+ 4 MINI CHOCOLATINES", 175, CH, anchor="start"),
         '</g>', prix(1130, 4830, 800),
         f'<g id="LOGO_MENTIONS">{badge_fidelite(2500, 5420, 1200)}{mention()}</g>']
    return "\n".join(b)

if __name__ == "__main__":
    for nom, f in (("a-miroir", piste_a), ("b-couronne", piste_b), ("c-typo", piste_c), ("d-cascade", piste_d)):
        p = HERE / f"galzin-aquilux-mini-viennoiseries-40x60-piste-{nom}.svg"
        p.write_text(svg(W, H, f(), f"Galzin - Aquilux lot de 8 minis - piste {nom}"), encoding="utf-8"); print(p.name)

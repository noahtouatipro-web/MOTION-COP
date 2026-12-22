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

def mini(p, cx, cy, w, rot=0, px=600):
    """Photo centrée sur (cx, cy) ; la chocolatine est un peu plus compacte que le croissant."""
    k = 1.0 if p == CRO else 0.86
    n[0] += 1
    return image(p, cx - w * k / 2, cy - w * k * 0.33, w * k, w * k * 0.66, px, rot=rot, id=f"mini-{n[0]}")

def prix(cx, cy, rx=800):
    """Ovale 2027. Tout est ancré sur un axe (x0) : le « 3 » finit à gauche, « €90 » et la mention partent à droite,
    pour que rien ne se chevauche quelle que soit la largeur réelle des polices dans Illustrator."""
    k = rx / 800
    x0 = cx - 110 * k
    return (f'<g id="PRIX"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx*0.775:.0f}" fill="url(#Cuivre2027)" stroke="{CH}" stroke-width="{34*k:.0f}"/>'
            + text(x0 - 15*k, cy + 310*k, "3", 820*k, CH, anchor="end")
            + text(x0 + 25*k, cy - 30*k, "€90", 390*k, CH, anchor="start")
            + text(x0 + 45*k, cy + 130*k, "Soit 0,49€ pièce", 70*k, CH, HEROICA, anchor="start", italic=True)
            + text(x0 + 45*k, cy + 235*k, "au lieu de 0,55€ !", 70*k, CH, HEROICA, anchor="start", italic=True) + '</g>')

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
    vague = "M0 3780 C 800 3530, 1600 4050, 2400 3900 S 3500 4450, {w} 4300 V{h} H0 Z"
    chute = [(CRO, 3330, 420, 760, 32), (CHO, 3050, 900, 880, -24), (CRO, 3360, 1480, 1000, 38), (CHO, 2850, 2050, 1120, -16),
             (CRO, 3270, 2720, 1260, 22), (CHO, 2930, 3420, 1400, -20), (CRO, 3150, 4100, 1500, 12), (CHO, 2850, 4780, 1650, -8)]
    miettes = [(2900, 420, 16), (3720, 760, 12), (2620, 1250, 14), (3820, 1900, 18), (2480, 2500, 13), (3860, 3150, 16),
               (2400, 2950, 10), (3700, 3620, 14), (2300, 4350, 18), (3850, 4800, 15), (2050, 4900, 12), (3650, 5350, 16),
               (2200, 5300, 10), (3000, 1280, 10), (3760, 2350, 11)]
    b = [f'<clipPath id="CLIP_PAGE"><rect width="{W}" height="{H}"/></clipPath>'
         f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/><g clip-path="url(#CLIP_PAGE)">{motif(W, H, pas=420, trait=6)}</g></g>',
         f'<g id="VAGUE"><path d="{vague.format(w=W, h=H)}" fill="url(#Cuivre2027)" transform="translate(0 -75)"/>'
         f'<path d="{vague.format(w=W, h=H)}" fill="{CH}"/><clipPath id="CLIP_VAGUE"><path d="{vague.format(w=W, h=H)}"/></clipPath>'
         f'<g clip-path="url(#CLIP_VAGUE)">{motif(W, 2600, couleur="#45291E", pas=420, trait=6, y0=3500, id="MOTIF_CHOCOLAT")}</g></g>',
         '<g id="MIETTES" fill="#C58243">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*0.7:.0f}" transform="rotate({(x+y)%90} {x} {y})"/>' for x, y, r in miettes) + '</g>',
         '<g id="PHOTOS">' + "".join(mini(*m) for m in chute) + '</g>',
         '<g id="TEXTES">',
         slab(270, 700, "Mini", 620, CH, "start"), slab(280, 1110, "viennoiseries", 300, CH, "start"),
         f'<rect x="280" y="1250" width="1180" height="300" rx="150" fill="{CH}"/>',
         text(870, 1475, "PUR BEURRE", 200, CJ, spacing=4),
         text(280, 2060, "LE LOT DE", 380, CH, anchor="start", spacing=6),
         text(260, 3130, "8", 1120, CH, anchor="start"),
         text(930, 2670, "MINIS", 520, CH, anchor="start"),
         text(930, 2910, "4 CROISSANTS", 180, CH, anchor="start"),
         text(930, 3130, "+ 4 CHOCOLATINES", 180, CH, anchor="start"),
         slab(2950, 5610, "À partager…", 190, CR), slab(2950, 5840, "ou pas !", 190, CJ),
         '</g>', prix(1230, 4300, 940),
         f'<g id="LOGO_MENTIONS">{badge_fidelite(330, 5210, 1500)}{mention()}</g>']
    return "\n".join(b)

def largeur_impact(txt, corps):
    """Largeur réelle d'un texte en Impact (si la police est là), sinon estimation prudente."""
    f = HERE / "../../.claude/skills/galzin-da/assets/fonts-apercu/Impact.TTF"
    if f.exists():
        from PIL import ImageFont
        return ImageFont.truetype(str(f), 1000).getlength(txt) * corps / 1000
    return len(txt) * corps * 0.56

def eclat(cx, cy, r, n=14, rot=0):
    """Éclat dentelé cuivré (comme « NOUVEAU ! » sur les visuels réseaux)."""
    pts = []
    for i in range(n * 2):
        a = math.radians(rot + i * 180 / n)
        rr = r * (1 + 0.12 * ((i * 5) % 3 - 1)) if i % 2 == 0 else r * 0.6
        pts.append(f"{cx + rr * math.cos(a):.0f},{cy + rr * math.sin(a):.0f}")
    return f'<polygon points="{" ".join(pts)}" fill="url(#Cuivre2027)" stroke="{CH}" stroke-width="26" stroke-linejoin="round"/>'

def etincelle(x, y, r, fill="#EDB868"):
    return (f'<path fill="{fill}" d="M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r}Z"/>')

def ombre(cx, cy, rx, ry, o=0.5):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#OMBRE)" opacity="{o}"/>'

def piste_e():
    """Gourmand : deux minis géants en héros qui sortent du cadre, les autres qui tombent dessus, éclat « LOT DE 8 »."""
    courbe = "M0 2080 C 900 2450, 2200 1650, {w} 1930 V{h} H0 Z"
    titre, large = "MINI VIENNOISERIES", W - 560
    corps = 100 * large / largeur_impact(titre, 100)
    b = [f'<defs><radialGradient id="CHOCO_CHAUD" cx="0.55" cy="0.55" r="0.7"><stop offset="0" stop-color="#7A4426"/>'
         f'<stop offset="0.55" stop-color="#4A2A1C"/><stop offset="1" stop-color="{CH}"/></radialGradient>'
         f'<radialGradient id="OMBRE"><stop offset="0" stop-color="#140904" stop-opacity="0.9"/><stop offset="1" stop-color="#140904" stop-opacity="0"/></radialGradient>'
         f'<clipPath id="CLIP_PAGE"><rect width="{W}" height="{H}"/></clipPath><clipPath id="CLIP_COURBE"><path d="{courbe.format(w=W, h=H)}"/></clipPath></defs>',
         f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/><g clip-path="url(#CLIP_PAGE)">{motif(W, 2600, pas=420, trait=6)}</g></g>',
         f'<g id="COURBE"><path d="{courbe.format(w=W, h=H)}" fill="url(#Cuivre2027)" transform="translate(0 -70)"/>'
         f'<path d="{courbe.format(w=W, h=H)}" fill="url(#CHOCO_CHAUD)"/>'
         f'<g clip-path="url(#CLIP_COURBE)" opacity="0.55">{motif(W, 4300, couleur="#5A3423", pas=420, trait=6, y0=1800, id="MOTIF_CHOCOLAT")}</g></g>',
         '<g id="PICTOS">' + eclat(1020, 3340, 640, rot=-8)
         + "".join(etincelle(x, y, r) for x, y, r in [(1820, 2760, 90), (300, 3950, 70), (2250, 3500, 60), (3750, 3750, 75), (2050, 2350, 50)])
         + '<g fill="#C58243">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*0.7:.0f}"/>' for x, y, r in
                                         [(2950, 2250, 16), (3800, 2600, 14), (2350, 2950, 15), (3050, 3050, 12), (3850, 3250, 16), (2500, 3650, 13), (3600, 1650, 12), (2800, 900, 12)]) + '</g></g>',
         '<g id="PHOTOS" clip-path="url(#CLIP_PAGE)">',
         ombre(2100, 5560, 2100, 330), ombre(3300, 2330, 380, 90, 0.35), ombre(2700, 2930, 430, 100, 0.35), ombre(3400, 3520, 500, 110, 0.35),
         mini(CRO, 3530, 300, 640, 30), mini(CHO, 3080, 610, 720, -20),
         mini(CRO, 2950, 4250, 2700, -10, 1700), mini(CHO, 640, 4230, 1300, 18, 900), mini(CHO, 1450, 4930, 2800, 4, 1600),
         mini(CRO, 3330, 2080, 820, 35), mini(CHO, 2700, 2640, 960, -22), mini(CRO, 3400, 3180, 1120, 28),
         '</g><g id="TEXTES">',
         slab(280, 560, "Craquez pour nos", 290, CH, "start"),
         text(280, 1010 + corps * 0.36, titre, corps, CH, anchor="start"),
         slab(280, 1540, "4 mini croissants + 4 mini chocolatines, pur beurre", 138, CH, "start"),
         f'<g transform="rotate(-8 1020 3340)">' + text(1020, 3300, "LE LOT", 240, CH) + text(1020, 3570, "DE 8", 300, CH) + '</g>',
         '</g>',
         f'<g transform="rotate(-5 2950 5280)">{prix(2950, 5280, 860)}</g>',
         f'<g id="LOGO_MENTIONS">{badge_fidelite(280, 2260, 1000)}{mention()}</g>']
    return "\n".join(b)

if __name__ == "__main__":
    for nom, f in (("a-miroir", piste_a), ("b-couronne", piste_b), ("c-typo", piste_c), ("d-cascade", piste_d), ("e-gourmand", piste_e)):
        p = HERE / f"galzin-aquilux-mini-viennoiseries-40x60-piste-{nom}.svg"
        p.write_text(svg(W, H, f(), f"Galzin - Aquilux lot de 8 minis - piste {nom}"), encoding="utf-8"); print(p.name)

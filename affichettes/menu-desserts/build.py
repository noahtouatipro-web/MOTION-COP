"""Menu « Les desserts – Pâtisseries maison, sur place » Galzin, A4, tarifs 2026.

Usage : python3 build.py  ->  galzin-menu-desserts.svg (à ouvrir dans Illustrator,
puis Fichier > Enregistrer sous > Adobe Illustrator (.ai)).
Reprend la composition de l'ancienne page (source/ancienne-page-desserts.jpg), passée dans
la charte Galzin. Dessiné sur la grille de l'ancienne page (1414 x 2000) puis mis à
l'échelle 21 x 29,7 cm. Chaque ligne de la carte est un groupe : nom, pointillés, prix.

Pour changer un prix : modifier DESSERTS ci-dessous et relancer, ou éditer le texte
directement dans Illustrator.
"""
import base64
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, HEROICA, svg, text, image  # noqa: E402

W, H = 2100, 2970          # A4
GW, GH = 1414, 2000        # grille de l'ancienne page
K = W / GW
CH, CHF, CR = C["chocolat"], C["chocolat_fonce"], C["creme"]

# (nom affiché, prix, fichier photo, x/y/largeur/hauteur de la vignette)
# Prix : colonne « NOUVEAUX TARIFS » du fichier « NOUVEAUX TARIF 2026 » (pâtisseries individuelles).
# (*) = pas de nouveau tarif dans le fichier : ancien prix conservé, à confirmer.
GAUCHE = [
    ("Tartelette pommes", "3,60€", "tartelette-pommes", (59, 827, 105, 81)),
    ("Tartelette nounours", "4,60€", "tartelette-nounours", (62, 924, 93, 81)),
    ("Tartelette citron", "3,90€", "tartelette-citron", (48, 1010, 106, 93)),
    ("Tartelette poire", "3,80€", "tartelette-poire", (55, 1115, 108, 85)),        # (*) absente du fichier
    ("Tartelette abricots", "3,80€", "tartelette-abricots", (56, 1216, 110, 74)),
    ("Éclair chocolat", "3,65€", "eclair-chocolat", (64, 1308, 96, 91)),
    ("Éclair café", "3,65€", "eclair-cafe", (65, 1407, 94, 88)),
    ("Framboisier", "3,95€", "framboisier", (63, 1500, 94, 92)),
    ("Millefeuille", "3,85€", "millefeuille", (64, 1617, 101, 64)),
]
DROITE = [
    ("Tartelette fraises", "3,80€", "tartelette-fraises", (745, 845, 96, 76)),
    ("Macaron framboise", "4,95€", "macaron-framboise", (732, 936, 107, 75)),
    ("Part de flaune", "3,20€", "part-de-flaune", (743, 1030, 95, 71)),            # (*) fichier : flaune au kg seulement
    ("Royal", "3,95€", "royal", (739, 1124, 101, 71)),
    ("Russe", "3,90€", "russe", (738, 1213, 101, 75)),                             # (*) case « nouveau tarif » vide
    ("Flan", "3,75€", "flan", (739, 1312, 99, 65)),
    ("Browkies", "2,75€", "browkies", (730, 1386, 107, 100)),
    ("Muffin chocolat", "2,80€", "muffin-chocolat", (744, 1493, 88, 92)),
    ("Salade de fruits", "3,80€", "salade-de-fruits", (739, 1594, 101, 74)),
]
PAD = 2  # marge ajoutée autour des vignettes par decoupe.py


def lisse(pts, ferme=False):
    """Courbe douce (Catmull-Rom -> Bézier) passant par les points."""
    n = len(pts)
    def p(i):
        return pts[i % n] if ferme else pts[max(0, min(n - 1, i))]
    d = f"M{pts[0][0]:.0f} {pts[0][1]:.0f}"
    for i in range(n if ferme else n - 1):
        p0, p1, p2, p3 = p(i - 1), p(i), p(i + 1), p(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.0f} {p2[1]:.0f}"
    return d


# --- Contours relevés sur l'ancienne page ------------------------------------------------
BAS_BANDEAU = [  # bord bas du bandeau chocolat, de gauche à droite
    (0, 582), (60, 610), (120, 628), (180, 639), (240, 642), (300, 638), (360, 626), (420, 606),
    (480, 584), (560, 580), (640, 592), (710, 618), (760, 647), (800, 668), (860, 689), (920, 700),
    (1000, 705), (1080, 701), (1160, 689), (1240, 681), (1300, 687), (1360, 703), (1414, 710)]
BORD_PHOTO = [  # bord arrondi de la photo (axe du liseré crème), du haut vers la gauche
    (581, -6), (597, 25), (610, 50), (622, 75), (631, 100), (638, 125), (644, 150), (647, 175),
    (649, 200), (649, 225), (648, 250), (646, 275), (641, 300), (635, 325), (627, 350),
    (606, 400), (576, 448), (536, 494), (490, 532), (450, 557), (405, 577), (360, 592),
    (300, 602), (240, 603), (180, 594), (120, 575), (60, 544), (0, 497), (-8, 490)]
COLLINES = [  # bosses chocolat du bas de page (x gauche, x droit, y du sommet)
    (62, 150, 1975), (160, 250, 1944), (360, 565, 1922), (578, 802, 1930), (952, 1140, 1945), (1140, 1272, 1949)]


def bandeau():
    d = "M0 0H1414V710" + lisse(list(reversed(BAS_BANDEAU)))[len("M1414 710"):] + "Z"
    o = f'<path id="bandeau-haut" fill="{CH}" d="{d}"/>'
    # rubans (crème, caramel) à droite du logo
    o += (f'<path id="ruban-creme" fill="{CR}" d="M790 517C880 548 990 556 1100 532C1210 506 1290 470 1385 462'
          f'L1383 512C1300 514 1220 532 1140 550C1010 578 880 566 790 517Z"/>'
          f'<path id="ruban-caramel" fill="{C["caramel"]}" d="M1185 561C1250 541 1320 530 1383 528L1383 542'
          f'C1320 543 1250 549 1185 561Z"/>'
          f'<path id="ruban-fin" fill="{CR}" d="M752 566C790 612 900 642 1170 633C1010 646 850 646 775 604'
          f'C762 594 755 581 752 566Z"/>')
    return o


def bas_de_page():
    o = f'<path fill="{CH}" d="M0 1813C36 1826 62 1880 64 1940C66 1975 60 2000 60 2000H0Z"/>'
    for x0, x1, top in COLLINES:
        m, l = (x0 + x1) / 2, (x1 - x0)
        o += (f'<path fill="{CH}" d="M{x0 - l * 0.12:.0f} 2000C{x0 + l * 0.12:.0f} 2000 {m - l * 0.28:.0f} {top} {m:.0f} {top}'
              f'C{m + l * 0.28:.0f} {top} {x1 - l * 0.12:.0f} 2000 {x1 + l * 0.12:.0f} 2000Z"/>')
    return '<g id="vagues-bas">' + o + '</g>'


def photo_muffin():
    """Photo d'en-tête (JPEG intégré), masquée par le bord arrondi ; liseré crème par-dessus."""
    d = base64.b64encode((HERE / "images/photo-muffin.jpg").read_bytes()).decode()
    bord = lisse(BORD_PHOTO)
    return (f'<defs><clipPath id="ClipMuffin"><path d="{bord}L-8 -6Z"/></clipPath></defs>'
            f'<g id="photo-muffin" clip-path="url(#ClipMuffin)">'
            f'<image x="0" y="0" width="700" height="640" preserveAspectRatio="none" '
            f'xlink:href="data:image/jpeg;base64,{d}"/></g>'
            f'<path id="lisere-photo" d="{bord}" fill="none" stroke="{CR}" stroke-width="13"/>')


def larg(txt, size):
    """Largeur estimée d'un texte Eroika Slab Bold (un peu large, pour que les pointillés ne touchent pas)."""
    etroit, large = "iljtfr.,;:'’ ", "mwMW"
    return sum(0.32 if c in etroit else 0.86 if c in large else 0.66 if c.isupper() else 0.56 for c in txt) * size


def carte(lignes, x_nom, x_prix, y0, pas=95, size=31):
    o = []
    for i, (nom, prix, _, _cadre) in enumerate(lignes):
        yb = y0 + i * pas
        debut, fin = x_nom + larg(nom, size) + 12, x_prix - larg(prix, size) - 10
        o.append(f'<g id="ligne-{_}">'
                 + text(x_nom, yb, nom, size, CH, HEROICA, "start", bold=True)
                 + f'<path d="M{debut:.0f} {yb - 2:.0f}H{fin:.0f}" stroke="{CH}" stroke-width="3.2" '
                   f'stroke-dasharray="0.1 8" stroke-linecap="round"/>'
                 + text(x_prix, yb, prix, size, CH, HEROICA, "end", bold=True) + '</g>')
    return "".join(o)


def vignettes(lignes):
    return "".join(image(HERE / f"images/{f}.png", x - PAD, y - PAD, w + 2 * PAD, h + 2 * PAD, 400, id=f"photo-{f}")
                   for _, _, f, (x, y, w, h) in lignes)


def tirets_fins(cx, cy, cote, color, k=1.0):
    """Trois petits traits décoratifs (comme autour des accroches de la charte)."""
    sg = -1 if cote == "g" else 1
    return (f'<g fill="none" stroke="{color}" stroke-width="{5 * k:.1f}" stroke-linecap="round">'
            f'<path d="M{cx} {cy - 13 * k:.0f}l{sg * 26 * k:.0f} {-11 * k:.0f}"/><path d="M{cx} {cy}l{sg * 34 * k:.0f} 0"/>'
            f'<path d="M{cx} {cy + 13 * k:.0f}l{sg * 26 * k:.0f} {11 * k:.0f}"/></g>')


def cloche(cx, cy, s=1.0):
    """Petite cloche qui sonne (vectorielle), sur un rond blanc qui coupe le cadre de l'étiquette."""
    return (f'<g id="cloche" transform="translate({cx} {cy}) rotate(-18) scale({s})">'
            f'<circle r="40" fill="#FFFFFF"/>'
            f'<path fill="{CHF}" d="M0 -30C-4 -30 -6 -27 -6 -24C-17 -20 -22 -10 -22 2V12L-29 21V25H29V21L22 12V2'
            f'C22 -10 17 -20 6 -24C6 -27 4 -30 0 -30Z"/>'
            f'<path fill="{CHF}" d="M-8 29H8C8 34 4 37 0 37C-4 37 -8 34 -8 29Z"/>'
            f'<g fill="none" stroke="{CHF}" stroke-width="3.6" stroke-linecap="round">'
            f'<path d="M-30 -18C-35 -9 -36 2 -33 11"/><path d="M-38 -24C-45 -11 -46 4 -41 17"/>'
            f'<path d="M30 -18C35 -9 36 2 33 11"/><path d="M38 -24C45 -11 46 4 41 17"/></g></g>')


def menu():
    L = [f'<g id="FOND"><rect width="{GW}" height="{GH}" fill="#FFFFFF"/></g>']
    L.append('<g id="VAGUES">' + bandeau() + bas_de_page() + '</g>')
    L.append('<g id="PHOTOS">' + photo_muffin() + vignettes(GAUCHE) + vignettes(DROITE) + '</g>')

    # --- titre -----------------------------------------------------------------------
    titre = (text(1040, 166, "LES DESSERTS", 116, CR, IMPACT, spacing=2)
             + text(1010, 282, "Pâtisseries", 96, C["cuivre_clair"], HEROICA, italic=True, bold=True)
             + text(1085, 382, "Maison", 96, C["cuivre_clair"], HEROICA, italic=True, bold=True)
             + text(1030, 462, "sur place", 50, CR, HEROICA, bold=True)
             + tirets_fins(898, 447, "g", CR) + tirets_fins(1162, 447, "d", CR))
    # --- étiquette de rubrique ---------------------------------------------------------
    rubrique = (f'<g id="rubrique-desserts"><circle cx="54" cy="714" r="7.5" fill="{C["caramel"]}"/>'
                f'<circle cx="100" cy="736" r="14" fill="{C["caramel"]}"/>'
                f'<ellipse cx="252" cy="762" rx="134" ry="50" fill="{C["caramel"]}" transform="rotate(-3 252 762)"/>'
                + text(252, 780, "Desserts", 54, CR, HEROICA, italic=True, bold=True, rot=-3) + '</g>')
    # --- trait pointillé central ---------------------------------------------------------
    trait = (f'<path id="trait-central" d="M715 628V1930" fill="none" stroke="{CH}" stroke-width="3" '
             f'stroke-dasharray="6 6"/>')
    # --- étiquette « selon saison et disponibilité » ---------------------------------------
    etiquette = (f'<g id="etiquette-saison" transform="rotate(-5.5 722 1806)">'
                 f'<rect x="572" y="1734" width="300" height="144" fill="#FFFFFF" stroke="{CHF}" stroke-width="3.2"/>'
                 f'<rect x="590" y="1744" width="264" height="124" fill="url(#OrangeRouge)"/>'
                 + text(722, 1800, "selon saison", 33, "#FFFFFF", HEROICA, italic=True, bold=True)
                 + text(722, 1840, "et disponibilité", 33, "#FFFFFF", HEROICA, italic=True, bold=True)
                 + '</g>' + cloche(706, 1730, 0.92))
    L.append('<g id="TEXTES">' + titre + rubrique + trait
             + '<g id="CARTE">' + carte(GAUCHE, 183, 664, 891) + carte(DROITE, 858, 1342, 893) + '</g>'
             + etiquette + '</g>')
    L.append('<g id="LOGO_MENTIONS">'
             + image(HERE / "images/galzin-logo.png", 620 - 158, 507 - 158, 316, 316, 1200, id="galzin-logo")
             + text(1396, 1985, "Photos non contractuelles", 22, CH, HEROICA, "start", italic=True, rot=-90)
             + '</g>')
    body = f'<g transform="scale({K:.6f})">' + "\n".join(L) + '</g>'
    return svg(W, H, body, "Galzin - Menu desserts (tarifs 2026)")


if __name__ == "__main__":
    s = menu()
    (HERE / "galzin-menu-desserts.svg").write_text(s, encoding="utf-8")
    print(f"{len(s) / 1e6:.1f} Mo")

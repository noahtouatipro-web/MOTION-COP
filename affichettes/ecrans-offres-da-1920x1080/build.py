"""Écrans « offres » Galzin 1920 x 1080 px dans la nouvelle DA : un SVG par panneau, modifiable dans Illustrator.

Mêmes informations que les 6 panneaux d'origine (dossier ../ecrans-offres-1920x1080/reference), habillées
dans la charte : Impact + Eroika Slab, chocolat / crème / sable / cuivre, vagues, logo rond, ovales de prix.

Usage : python3 build.py [--dest=<dossier>]
Pour changer un prix : modifier PRIX ci-dessous puis relancer (ou éditer le texte dans Illustrator).
"""
import sys
from html import escape
from pathlib import Path

from PIL import Image

HERE = Path(__file__).parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, DEFS, HEROICA, IMPACT, _graisses, badge_fidelite, image, logo, plus, text, tirets  # noqa: E402

W, H = 1920, 1080
CH, CF, CR, SA, CA = C["chocolat"], C["chocolat_fonce"], C["creme"], C["sable"], C["caramel"]
CUC, CUF = C["cuivre_clair"], C["cuivre_fonce"]

# --- Tarifs 2026 (colonne « NOUVEAUX TARIFS » du fichier Excel) ----------------------------------
PRIX = {
    "cafe": "1,65€", "cafe_deca": "1,65€", "cafe_noisette": "1,75€", "cafe_double": "2,55€",
    "cafe_creme": "2,85€", "chocolat_chaud": "2,35€", "the_infusion": "2,90€",
    "petit_dej": "2,60€",
    "croissant_piece_par4": "0,94€", "croissant_les4": "3,75€", "croissant_seul": "1,25€",
    "chocolatine_piece_par4": "1,09€", "chocolatine_les4": "4,35€", "chocolatine_seule": "1,45€",
    "lot3_patisseries": "10,90€", "lot3_traiteur": "9,90€", "lot3_viennoiseries": "6,50€",
    "lot8_viennoiseries": "7,60€",
}

PHOTOS = {
    "croissant": ROOT / "videos/galzin-affiches/assets/img/croissant.png",
    "chocolatine": ROOT / "videos/galzin-affiches/assets/img/chocolatine.png",
    "cafe": ROOT / "affichettes/formule-matin-a3/images/cafe-allonge.png",
}

EXTRA_DEFS = (
    f'<radialGradient id="Ombre" cx="0.5" cy="0.5" r="0.5">'
    f'<stop offset="0" stop-color="{CF}" stop-opacity="0.5"/>'
    f'<stop offset="0.6" stop-color="{CF}" stop-opacity="0.22"/>'
    f'<stop offset="1" stop-color="{CF}" stop-opacity="0"/></radialGradient>'
    f'<radialGradient id="Halo" cx="0.5" cy="0.5" r="0.5">'
    f'<stop offset="0" stop-color="{CUC}" stop-opacity="0.34"/>'
    f'<stop offset="1" stop-color="{CUC}" stop-opacity="0"/></radialGradient>'
)

# Largeurs approximatives (en em) pour caler les textes sans mesurer les polices
_WI = {"I": .29, "J": .34, " ": .19, "M": .72, "W": .79, "E": .43, "É": .43, "F": .40, "L": .40, "T": .45,
       "Y": .47, "Z": .44, ",": .2, "*": .32, "%": .66}
K_PRIX = 0.52


def wi(txt, size, sp=0):
    """Largeur estimée d'un texte Impact."""
    return sum(_WI.get(c, .53) for c in txt) * size + sp * len(txt)


def we(txt, size):
    """Largeur estimée d'un texte Eroika Slab."""
    return sum(.24 if c == " " else .33 if c in "iltfrj,.':" else .8 if c in "mw" else .54 for c in txt) * size


def svg_px(body, title):
    """SVG en pixels : s'ouvre dans Illustrator avec un plan de travail 1920 x 1080 px."""
    defs = DEFS.replace("</defs>", EXTRA_DEFS + "</defs>")
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n'
            f'  <title>{escape(title, quote=False)}</title>{defs}\n{_graisses(body)}\n</svg>\n')


def calques(fond, vagues, photos, textes, prix, logo_m):
    return "\n".join([
        f'<g id="FOND">{fond}</g>', f'<g id="VAGUES">{vagues}</g>', f'<g id="PHOTOS">{photos}</g>',
        f'<g id="TEXTES">{textes}</g>', f'<g id="PRIX">{prix}</g>', f'<g id="LOGO_MENTIONS">{logo_m}</g>',
    ])


def panneau_droit(x0, id="panneau-chocolat"):
    """Panneau chocolat ondulé à droite (bord gauche vers x0) + liseré caramel."""
    def courbe(x):
        return f"C{x + 80} 200 {x - 80} 380 {x - 20} 600C{x + 30} 790 {x + 10} 950 {x - 60} 1080"
    return (f'<path id="{id}" fill="{CH}" d="M{W} 0H{x0}{courbe(x0)}H{W}Z"/>'
            f'<path id="lisere" fill="none" stroke="{CA}" stroke-width="9" d="M{x0 - 28} 0{courbe(x0 - 28)}"/>')


def eroika(x, y, txt, size, fill, anchor="middle", italic=False):
    return text(x, y, txt, size, fill, font=HEROICA, anchor=anchor, italic=italic, bold=True)


def accroche(cx, y, txt, size, encre, id="accroche", k=0.36):
    """Accroche Eroika Slab Bold Italic entre tirets décoratifs (y = ligne de base)."""
    w = we(txt, size) * 0.96
    cy = y - size * 0.3
    return (f'<g id="{id}">' + eroika(cx, y, txt, size, encre, italic=True)
            + tirets(cx - w / 2 - 28, cy, "g", encre, k=k) + tirets(cx + w / 2 + 28, cy, "d", encre, k=k) + '</g>')


def ovale(cx, cy, rx, ry, prix, rot=-5, size=None, sous=None, sous_size=0, id="ovale-prix"):
    """Ovale de prix cuivré, contour chocolat foncé, prix Eroika Slab Bold (+ petite ligne dessous)."""
    size = size or min(ry * 1.2, 2 * rx * 0.82 / (len(prix) * K_PRIX))
    o = (f'<g id="{id}" transform="rotate({rot} {cx} {cy})">'
         f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#Cuivre)" stroke="{CF}" stroke-width="9"/>')
    y = cy + size * 0.34 - (sous_size * 0.55 if sous else 0)
    o += eroika(cx, y, prix, size, CF)
    if sous:
        o += eroika(cx, y + sous_size * 1.12, sous, sous_size, CF)
    return o + '</g>'


def pilule(cx, cy, txt, size=56, rot=-5, id="promo"):
    """Étiquette promo orange-rouge (« 3+1 OFFERT », « SUR SÉLECTION* »)."""
    w, h = wi(txt, size) + 70, size * 1.6
    return (f'<g id="{id}" transform="rotate({rot} {cx} {cy})">'
            f'<rect x="{cx - w / 2:.0f}" y="{cy - h / 2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{h / 2:.0f}" '
            f'fill="url(#OrangeRouge)" stroke="{CR}" stroke-width="6"/>'
            + text(cx, cy + size * 0.38, txt, size, C["blanc"]) + '</g>')


def produit(nom, cx, cy, max_w, max_h, halo=False, rot=0):
    """Photo détourée centrée sur (cx, cy) + ombre portée douce (et halo cuivré sur fond chocolat)."""
    src = PHOTOS[nom]
    iw, ih = Image.open(src).size
    s = min(max_w / iw, max_h / ih)
    w, h = iw * s, ih * s
    o = ""
    if halo:
        r = max(w, h)
        o += f'<ellipse id="halo-{nom}" cx="{cx:.0f}" cy="{cy:.0f}" rx="{r * 0.72:.0f}" ry="{r * 0.58:.0f}" fill="url(#Halo)"/>'
    o += (f'<ellipse id="ombre-{nom}" cx="{cx:.0f}" cy="{cy + h / 2 - 6:.0f}" rx="{w * 0.47:.0f}" '
          f'ry="{max(22, h * 0.075):.0f}" fill="url(#Ombre)"/>')
    return o + image(src, cx - w / 2, cy - h / 2, w, h, max_px=1200, rot=rot, id=f"photo-{nom}")


def mention(x, y, encre, ancre, txt="Photos non contractuelles", size=22, rot=0):
    return text(x, y, txt, size, encre, font=HEROICA, anchor=ancre, italic=True, bold=True, rot=rot)


# --- 1. Café (carte) + Petit déjeuner -------------------------------------------------------------
def panneau_1():
    fond = f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    vagues = (f'<path id="vague-basse" fill="{SA}" d="M0 1080V1000C260 940 620 1060 1130 960V1080Z"/>'
              + panneau_droit(1150))
    photos = produit("cafe", 890, 172, 320, 300) + produit("croissant", 1150, 215, 300, 240)

    carte = [("Café", "cafe"), ("Café déca", "cafe_deca"), ("Café noisette", "cafe_noisette"),
             ("Café double", "cafe_double"), ("Café crème", "cafe_creme"), ("Chocolat chaud", "chocolat_chaud"),
             ("Thé ou infusion", "the_infusion")]
    x_nom, x_prix, size = 90, 990, 58
    lignes = ""
    for i, (nom, cle) in enumerate(carte):
        y = 468 + i * 85
        lignes += (f'<g id="ligne-{cle}">' + eroika(x_nom, y, nom, size, CH, anchor="start")
                   + f'<path d="M{x_nom + we(nom, size) + 26:.0f} {y - 6}H{x_prix - we("0,00€", size) - 22:.0f}" fill="none" '
                     f'stroke="{CA}" stroke-width="6" stroke-dasharray="0.1 17" stroke-linecap="round"/>'
                   + eroika(x_prix, y, PRIX[cle], size, CH, anchor="end") + '</g>')
    textes = ('<g id="titre-cafe">' + text(252, 228, "CAFÉ", 194, CH, anchor="start") + '</g>'
              + accroche(480, 362, "Sur place ou à emporter", 54, CUF, id="accroche-cafe")
              + f'<g id="carte">{lignes}</g>'
              + '<g id="titre-petit-dejeuner">' + text(1600, 178, "PETIT", 132, CR) + text(1590, 340, "DÉJEUNER", 132, CR) + '</g>'
              + '<g id="formule">' + eroika(1570, 462, "Café + Croissant", 72, CR) + '</g>'
              + accroche(1575, 556, "ou Chocolatine", 66, CUC, id="accroche-petit-dejeuner"))
    prix = ovale(1570, 815, 295, 152, PRIX["petit_dej"])
    logo_m = logo(50, 38, 176) + mention(1895, 1058, CR, "end")
    return calques(fond, vagues, photos, textes, prix, logo_m)


# --- 2. Croissant / Chocolatine par 4 --------------------------------------------------------------
def panneau_2():
    fond = f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    bord = "C1010 180 910 360 950 560C985 740 990 900 930 1080"
    arche = "C680 975 820 925 960 925C1100 925 1240 975 1280 1080"
    vagues = (f'<path id="vague-basse" fill="{SA}" d="M0 1080V930C220 870 520 1000 960 900V1080Z"/>'
              f'<path id="panneau-chocolat" fill="{CH}" d="M{W} 0H960{bord}H{W}Z"/>'
              f'<path id="vague-chocolat-fonce" fill="{CF}" fill-opacity="0.55" d="M900 1080C1180 900 1520 1010 1920 830V1080Z"/>'
              f'<path id="lisere" fill="none" stroke="{CA}" stroke-width="9" d="M932 0C982 180 882 360 922 560C957 740 962 900 902 1080"/>'
              f'<path id="arche" fill="{SA}" d="M640 1080{arche}Z"/>'
              f'<path id="lisere-arche" fill="none" stroke="{CA}" stroke-width="9" d="M640 1080{arche}"/>')
    photos = produit("croissant", 320, 866, 480, 340) + produit("chocolatine", 1600, 868, 480, 320, halo=True)

    def moitie(dx, encre, encre_acc, titre, cx_titre, cle, offert, seul):
        o = f'<g id="titre-{cle}">' + text(cx_titre, 172, titre, 140, encre) + '</g>'
        o += accroche(cx_titre, 246, "Pur beurre", 54, encre_acc, id=f"accroche-{cle}")
        o += f'<g id="par-4-{cle}">' + text(dx + 228, 478, "PAR 4", 140, encre) + '</g>'
        o += f'<g id="offre-{cle}">' + eroika(dx + 228, 664, seul, 28, encre, italic=True) + '</g>'
        o += f'<g id="soit-{cle}">' + eroika(dx + 656, 668, f"soit {PRIX[cle + '_les4']} les 4", 46, encre) + '</g>'
        p = ovale(dx + 656, 448, 222, 146, PRIX[cle + "_piece_par4"], sous="la pièce", sous_size=44, id=f"ovale-{cle}")
        p += pilule(dx + 228, 566, offert, id=f"promo-{cle}")
        return o, p

    t1, p1 = moitie(0, CH, CUF, "CROISSANT", 440, "croissant", "3+1 OFFERT",
                    f"Le croissant vendu seul {PRIX['croissant_seul']}")
    t2, p2 = moitie(1000, CR, CUC, "CHOCOLATINE", 1480, "chocolatine", "3+1 OFFERTE",
                    f"La chocolatine vendue seule {PRIX['chocolatine_seule']}")
    textes = t1 + t2 + '<g id="slogan">' + eroika(960, 1040, "100% fait par nous", 50, CH, italic=True) + '</g>'
    logo_m = logo(875, 18, 170) + mention(1902, 1062, CR, "start", rot=-90)
    return calques(fond, vagues, photos, textes, p1 + p2, logo_m)


# --- 3 / 4 / 5. Prix garantis ----------------------------------------------------------------------
def panneau_garantis(cle, produit_3, selection, categorie, sujet):
    fond = f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    vagues = (f'<path id="vague-basse" fill="{SA}" d="M0 1080V900C240 840 600 980 1060 870V1080Z"/>'
              + panneau_droit(1080)
              + f'<path id="vague-chocolat-fonce" fill="{CF}" fill-opacity="0.55" d="M1010 1080C1260 900 1560 1000 1920 830V1080Z"/>')
    cx = 505
    lot = f"3 {produit_3}"
    s_lot = min(132, 860 / (wi(lot, 100) / 100))
    s_cat = min(84, 600 / (we(categorie, 100) / 100))
    textes = (f'<g id="lot">' + text(cx, 598, lot, s_lot, CH) + '</g>'
              + accroche(285, 694, "au choix", 64, CUF, id="accroche-au-choix")
              + '<g id="titre-prix-garantis">' + text(1500, 468, "PRIX", 176, CR) + text(1500, 646, "GARANTIS", 176, CR) + '</g>'
              + accroche(1500, 770, categorie, s_cat, CUC, id="accroche-categorie"))
    prix = (ovale(cx, 255, 400, 195, PRIX[cle], rot=-4)
            + pilule(722, 672, selection, size=50, id="selection")
            + '<g id="badge-fidelite">' + badge_fidelite(175, 790, 660) + '</g>')
    logo_m = (logo(1405, 62, 190)
              + '<g id="mention">' + mention(1500, 1012, CR, "middle", f"*{sujet} dans l'offre :", 26)
              + mention(1500, 1046, CR, "middle", "voir en magasin", 26) + '</g>')
    return calques(fond, vagues, "", textes, prix, logo_m)


# --- 6. Lot de 8 viennoiseries -----------------------------------------------------------------------
def panneau_6():
    fond = f'<rect width="{W}" height="{H}" fill="{CR}"/>'
    vagues = (f'<path id="vague-basse" fill="{SA}" d="M0 1080V900C260 830 640 990 1130 860V1080Z"/>'
              + panneau_droit(1180))
    photos = produit("croissant", 300, 850, 480, 380) + produit("chocolatine", 790, 868, 510, 360)
    textes = ('<g id="titre-croissants">' + text(640, 180, "4 CROISSANTS", 136, CH) + '</g>'
              + accroche(640, 252, "Pur beurre", 54, CUF, id="accroche-croissants")
              + '<g id="plus">' + plus(640, 338, 94, CH) + '</g>'
              + '<g id="titre-chocolatines">' + text(600, 512, "4 CHOCOLATINES", 136, CH) + '</g>'
              + accroche(600, 584, "Pur beurre", 54, CUF, id="accroche-chocolatines")
              + accroche(1550, 880, "100% fait par nous", 54, CUC, id="slogan"))
    prix = ovale(1550, 440, 335, 265, PRIX["lot8_viennoiseries"], sous="les 8", sous_size=88)
    logo_m = logo(50, 38, 170) + mention(1895, 1058, CR, "end")
    return calques(fond, vagues, photos, textes, prix, logo_m)


PANNEAUX = [
    ("1-cafe-petit-dejeuner", "Café et petit déjeuner", panneau_1),
    ("2-croissant-chocolatine-par-4", "Croissant et chocolatine par 4", panneau_2),
    ("3-prix-garantis-patisseries", "Prix garantis pâtisseries",
     lambda: panneau_garantis("lot3_patisseries", "PÂTISSERIES", "SUR SÉLECTION*", "Pâtisserie",
                              "Pâtisseries individuelles comprises")),
    ("4-prix-garantis-produits-traiteur", "Prix garantis produits traiteur",
     lambda: panneau_garantis("lot3_traiteur", "PRODUITS TRAITEUR", "SUR SÉLECTION*", "Produits traiteur",
                              "Produits traiteur compris")),
    ("5-prix-garantis-viennoiseries", "Prix garantis viennoiseries",
     lambda: panneau_garantis("lot3_viennoiseries", "VIENNOISERIES", "SUR TOUT*", "Viennoiseries",
                              "Viennoiseries comprises")),
    ("6-lot-8-viennoiseries", "Lot de 8 viennoiseries", panneau_6),
]


def main():
    dest = HERE
    for a in sys.argv[1:]:
        if a.startswith("--dest="):
            dest = Path(a[7:])
    for nom, titre, fn in PANNEAUX:
        out = dest / f"galzin-offre-da-{nom}.svg"
        out.write_text(svg_px(fn(), f"Galzin - Écran offre 1920x1080 - {titre}"), encoding="utf-8")
        print(out.name, f"{out.stat().st_size / 1e6:.1f} Mo")


if __name__ == "__main__":
    main()

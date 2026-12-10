"""Panneaux écran Galzin 1920 x 1080 px : un SVG par produit (charte Galzin, modifiable dans Illustrator).

Usage : python3 build.py  ->  galzin-ecran-NN-<produit>.svg (1 unité = 1 px, plan de travail 1920 x 1080).

Pour changer un prix : modifier la colonne « prix » de PANNEAUX ci-dessous puis relancer le script
(ou éditer directement le texte de l'ovale dans Illustrator). Prix vide = ovale vide.
"""
import sys
from html import escape
from pathlib import Path

from PIL import Image

HERE = Path(__file__).parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, DEFS, HEROICA, IMPACT, _graisses, image, logo, text, tirets  # noqa: E402

W, H = 1920, 1080
IMG = ROOT / "videos/galzin-affiches/assets/img"
CH, CF, CR, SA, CA = C["chocolat"], C["chocolat_fonce"], C["creme"], C["sable"], C["caramel"]
CUC, CUF, TU = C["cuivre_clair"], C["cuivre_fonce"], C["turquoise"]

# (photo, catégorie, lignes du titre, accroche, prix, étiquette promo, gabarit)
#   gabarit : "cote" (produit à côté du texte) ou "large" (produit long sous le titre)
#   prix "" = ovale vide (prix à compléter)
PANNEAUX = [
    ("croissant", "VIENNOISERIE", ["CROISSANT", "PUR BEURRE"], "Feuilleté, doré, croustillant", "1,20€", "", "cote"),
    ("tropezienne", "PÂTISSERIE", ["TROPÉZIENNE", "INDIVIDUELLE"], "Brioche moelleuse et crème légère", "", "", "cote"),
    ("parisien", "SNACKING", ["LE PARISIEN"], "Jambon blanc, cornichons", "", "", "large"),
    ("baba", "PÂTISSERIE", ["BABA", "AU RHUM"], "Bien imbibé, chantilly généreuse", "", "", "cote"),
    ("chocolatine", "VIENNOISERIE", ["CHOCOLATINE", "PUR BEURRE"], "Le classique du matin", "1,40€", "", "cote"),
    ("feuillete-pomme", "PÂTISSERIE", ["TARTELETTE", "POMME"], "Pommes fondantes, pâte feuilletée", "", "", "cote"),
    ("italien", "SNACKING", ["L'ITALIEN"], "Pain aux graines, viande séchée, poivrons", "", "", "large"),
    ("donut", "PÂTISSERIE", ["DONUT"], "Moelleux et sucré", "", "", "cote"),
    ("baguette", "BOULANGERIE", ["BAGUETTE GALZIN"], "Cuite chaque jour", "1,00€", "", "large"),
    ("tarte-fraises", "PÂTISSERIE", ["TARTELETTE", "AUX FRAISES"], "Généreuse en fraises", "", "", "cote"),
    ("reblochon", "SNACKING", ["REBLOCHON"], "Pain aux graines, jambon cru, reblochon", "", "", "large"),
    ("brioche", "VIENNOISERIE", ["BRIOCHE", "FEUILLETÉE"], "Caramélisée au sucre", "", "", "cote"),
    ("tielle", "TRAITEUR", ["TIELLES", "INDIVIDUELLES"], "Faites maison", "11,90€", "LOT 3+1", "cote"),
    ("wrap", "SNACKING", ["WRAP"], "Frais et gourmand", "", "", "cote"),
    ("roule", "VIENNOISERIE", ["BRIOCHETTE", "FEUILLETÉE"], "Sucrée et fondante", "", "", "cote"),
    ("americain", "SNACKING", ["SANDWICH AMÉRICAIN"], "Frites, steak haché, sauces", "8,90€", "", "large"),
    ("flan", "PÂTISSERIE", ["FLAN", "PÂTISSIER"], "Onctueux et gourmand", "", "", "cote"),
    ("poulet-kebab", "SNACKING", ["POULET KEBAB"], "Poulet, concombre, salade", "", "", "large"),
    ("salade", "SNACKING", ["SALADE", "FRAÎCHEUR"], "Composée chaque jour", "", "", "cote"),
    ("mixte", "SNACKING", ["LE MIXTE"], "Jambon blanc, emmental", "", "", "large"),
    ("chevre-noix", "SNACKING", ["CHÈVRE NOIX"], "Jambon cru, chèvre, noix, salade", "", "", "large"),
]
FROID = {"salade", "wrap"}  # le turquoise est réservé au froid

# Largeurs moyennes estimées (en em) pour caler les textes sans mesurer les polices
K_IMPACT, K_EROIKA, K_PRIX = 0.47, 0.55, 0.58

EXTRA_DEFS = (
    f'<radialGradient id="Ombre" cx="0.5" cy="0.5" r="0.5">'
    f'<stop offset="0" stop-color="{CF}" stop-opacity="0.5"/>'
    f'<stop offset="0.6" stop-color="{CF}" stop-opacity="0.22"/>'
    f'<stop offset="1" stop-color="{CF}" stop-opacity="0"/></radialGradient>'
    f'<radialGradient id="Halo" cx="0.5" cy="0.5" r="0.5">'
    f'<stop offset="0" stop-color="{CUC}" stop-opacity="0.34"/>'
    f'<stop offset="1" stop-color="{CUC}" stop-opacity="0"/></radialGradient>'
)


def svg_px(body, title):
    """SVG en pixels : s'ouvre dans Illustrator avec un plan de travail 1920 x 1080 px."""
    defs = DEFS.replace("</defs>", EXTRA_DEFS + "</defs>")
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n'
            f'  <title>{escape(title, quote=False)}</title>{defs}\n{_graisses(body)}\n</svg>\n')


def larg(txt, size, k, spacing=0):
    return len(txt) * (size * k + spacing)


def couper(txt, size, max_w):
    """Coupe une accroche en deux lignes équilibrées si elle dépasse max_w."""
    if larg(txt, size, K_EROIKA) <= max_w or " " not in txt:
        return [txt]
    mots = txt.split(" ")
    best = min(range(1, len(mots)), key=lambda i: abs(len(" ".join(mots[:i])) - len(" ".join(mots[i:]))))
    return [" ".join(mots[:best]), " ".join(mots[best:])]


def etiquette(x, y, txt, fond, encre, ancre="start", size=40, h=66):
    """Étiquette catégorie (Impact espacé dans un cartouche arrondi). ancre : start | middle | end."""
    sp = 5
    w = larg(txt, size, 0.5, sp) + 64
    x0 = {"start": x, "middle": x - w / 2, "end": x - w}[ancre]
    return (f'<g id="categorie"><rect x="{x0:.0f}" y="{y - h / 2:.0f}" width="{w:.0f}" height="{h}" rx="{h / 2:.0f}" '
            f'fill="{fond}"/>'
            + text(x0 + w / 2 + sp / 2, y + size * 0.37, txt, size, encre, spacing=sp) + '</g>')


def ovale(cx, cy, rx, ry, prix, froid, rot=-5):
    """Ovale de prix cuivré (turquoise pour le froid), contour chocolat foncé. Vide si prix inconnu."""
    fill = "url(#Turquoise)" if froid else "url(#Cuivre)"
    o = (f'<g id="ovale-prix" transform="rotate({rot} {cx} {cy})">'
         f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{CF}" stroke-width="9"/>')
    if prix:
        size = min(ry * 1.2, 2 * rx * 0.8 / (len(prix) * K_PRIX))
        o += text(cx, cy + size * 0.34, prix, size, CF, font=HEROICA, bold=True)
    return o + '</g>'


def promo(cx, cy, txt, rot=-8):
    """Étiquette promo orange-rouge (« LOT 3+1 »)."""
    size = 58
    w, h = larg(txt, size, 0.52) + 60, 92
    return (f'<g id="promo" transform="rotate({rot} {cx} {cy})">'
            f'<rect x="{cx - w / 2:.0f}" y="{cy - h / 2:.0f}" width="{w:.0f}" height="{h}" rx="{h / 2:.0f}" '
            f'fill="url(#OrangeRouge)" stroke="{CR}" stroke-width="6"/>'
            + text(cx, cy + size * 0.37, txt, size, C["blanc"]) + '</g>')


def produit(nom, cx, cy, max_w, max_h, halo=False, halo_k=(0.72, 0.58)):
    """Photo détourée centrée sur (cx, cy) + ombre portée douce (et halo cuivré sur fond chocolat)."""
    src = HERE / "images" / f"{nom}.png"  # détourage retouché pour ces panneaux, sinon photo de la boucle écran
    if not src.exists():
        src = IMG / f"{nom}.png"
    iw, ih = Image.open(src).size
    s = min(max_w / iw, max_h / ih)
    w, h = iw * s, ih * s
    o = ""
    if halo:
        r = max(w, h)
        o += (f'<ellipse id="halo" cx="{cx:.0f}" cy="{cy:.0f}" rx="{r * halo_k[0]:.0f}" ry="{r * halo_k[1]:.0f}" '
              f'fill="url(#Halo)"/>')
    o += (f'<ellipse id="ombre" cx="{cx:.0f}" cy="{cy + h / 2 - 6:.0f}" rx="{w * 0.47:.0f}" '
          f'ry="{max(26, h * 0.075):.0f}" fill="url(#Ombre)"/>')
    o += image(src, cx - w / 2, cy - h / 2, w, h, max_px=1500, id=f"photo-{nom}")
    return o, w, h


def bloc_titre(cx, y0, y1, lignes, accroche, max_w, encre, encre_acc, taille_max, acc_size=54):
    """Titre Impact (chaque ligne ajustée à la largeur) + accroche Eroika Slab Bold Italic entre tirets,
    le tout centré verticalement entre y0 et y1."""
    tailles = [min(taille_max, max_w / (len(t) * K_IMPACT)) for t in lignes]
    if len(tailles) == 2:  # garder deux lignes de corps proches
        tailles = [min(t, min(tailles) * 1.25) for t in tailles]
    acc = couper(accroche, acc_size, max_w - 150)
    gap = 26
    gaps = [0] + [gap + (s * 0.22 if any(c in "ÉÈÊÀÂÎÔÇ" for c in t) else 0) for t, s in zip(lignes[1:], tailles[1:])]
    h_titre = sum(t * 0.80 for t in tailles) + sum(gaps)
    h_acc = acc_size * 1.18 * len(acc)
    y = y0 + ((y1 - y0) - (h_titre + 54 + h_acc)) / 2
    o = '<g id="titre">'
    for t, s, g in zip(lignes, tailles, gaps):
        y += g + s * 0.80
        o += text(cx, y, t, s, encre)
    o += '</g><g id="accroche">'
    y += 54
    y_acc0 = y
    for a in acc:
        y += acc_size * 1.18
        o += text(cx, y - acc_size * 0.3, a, acc_size, encre_acc, font=HEROICA, italic=True, bold=True)
    wa = max(larg(a, acc_size, K_EROIKA) for a in acc)
    cy = (y_acc0 + y) / 2 - acc_size * 0.02
    o += tirets(cx - wa / 2 - 26, cy, "g", encre_acc, k=0.36) + tirets(cx + wa / 2 + 26, cy, "d", encre_acc, k=0.36)
    return o + '</g>'


def mention(x, y, encre, ancre):
    return text(x, y, "Photos non contractuelles", 22, encre, font=HEROICA, italic=True, bold=True, anchor=ancre)


# --- Gabarit « côté » : texte dans une colonne, produit dans l'autre --------------------------
def panneau_cote(p, theme, droite):
    nom, cat, lignes, accroche, prix, etq, _ = p
    froid = nom in FROID
    acc = TU if froid else CA  # couleur du liseré / de l'étiquette

    def X(x):  # miroir quand le produit passe à gauche
        return x if droite else W - x

    miroir = "" if droite else f' transform="translate({W} 0) scale(-1 1)"'
    bord = "C1090 200 930 380 990 600C1040 790 1020 950 950 1080"
    lisere = "M1038 0C1118 200 958 380 1018 600C1068 790 1048 950 978 1080"

    if theme == "chocolat":  # texte crème sur chocolat, produit sur fond clair
        clair = SA if froid else CR
        fond = f'<rect width="{W}" height="{H}" fill="{clair}"/>'
        vagues = (f'<path id="vague-basse" fill="{CR if froid else SA}" d="M900 1080C1150 880 1500 1010 1920 790V1080Z"/>'
                  f'<path id="panneau-texte" fill="{CH}" d="M0 0H1010{bord}H0Z"/>'
                  f'<path id="lisere" fill="none" stroke="{acc}" stroke-width="9" d="{lisere}"/>')
        encre, encre_acc = CR, (C["turquoise_clair"] if froid else CUC)
        cat_fond, cat_encre = (TU, CR) if froid else (CUC, CF)
        halo, encre_mention = False, CH
    else:  # "creme" : texte chocolat sur crème, produit sur chocolat
        fond = f'<rect width="{W}" height="{H}" fill="{CR}"/>'
        vagues = (f'<path id="vague-basse" fill="{SA}" d="M0 1080V930C260 870 560 1010 1010 900V1080Z"/>'
                  f'<path id="panneau-produit" fill="{CH}" d="M1920 0H1010{bord}H1920Z"/>'
                  f'<path id="vague-produit" fill="{CF}" fill-opacity="0.55" d="M930 1080C1180 900 1520 1010 1920 800V1080Z"/>'
                  f'<path id="lisere" fill="none" stroke="{acc}" stroke-width="9" '
                  f'd="M982 0C1062 200 902 380 962 600C1012 790 992 950 922 1080"/>')
        encre, encre_acc = CH, CUF
        cat_fond, cat_encre = (TU, CR) if froid else (CH, CR)
        halo, encre_mention = True, CR

    ph, pw, phh = produit(nom, X(1470), 500, 800, 640, halo=halo)
    photos = ph
    textes = (etiquette(X(250), 125, cat, cat_fond, cat_encre, ancre="start" if droite else "end")
              + bloc_titre(X(500), 230, 1010, lignes, accroche, 800, encre, encre_acc, 260 if len(lignes) == 1 else 190))
    ox, oy = X(1610), 915
    prix_g = ovale(ox, oy, 250, 122, prix, froid, rot=-5 if droite else 5)
    if etq:
        prix_g += promo(ox - (150 if droite else -150), oy - 150, etq, rot=-8 if droite else 8)
    logo_g = logo(50 if droite else W - 50 - 176, 38, 176) + mention(X(1895), 1058, encre_mention, "end" if droite else "start")

    return "\n".join([
        f'<g id="FOND">{fond}</g>',
        f'<g id="VAGUES"{miroir}>{vagues}</g>',
        f'<g id="PHOTOS">{photos}</g>',
        f'<g id="TEXTES">{textes}</g>',
        f'<g id="PRIX">{prix_g}</g>',
        f'<g id="LOGO_MENTIONS">{logo_g}</g>',
    ])


# --- Gabarit « large » : titre en haut, produit long sur toute la largeur ----------------------
def panneau_large(p, theme):
    nom, cat, lignes, accroche, prix, etq, _ = p
    if theme == "chocolat":  # bandeau chocolat ondulé en haut, produit sur crème
        fond = f'<rect width="{W}" height="{H}" fill="{CR}"/>'
        vagues = (f'<path id="vague-basse" fill="{SA}" d="M0 900C400 810 900 990 1300 900C1600 835 1800 780 1920 750V1080H0Z"/>'
                  f'<path id="bandeau-haut" fill="{CH}" d="M0 0H1920V425C1600 545 1200 405 760 475C460 523 200 540 0 500Z"/>'
                  f'<path id="lisere" fill="none" stroke="{CA}" stroke-width="9" '
                  f'd="M0 526C200 566 460 549 760 501C1200 431 1600 571 1920 451"/>')
        encre, encre_acc, cat_fond, cat_encre = CR, CUC, CUC, CF
        halo, encre_mention, py = False, CH, 775
    else:  # "creme" : titre chocolat sur crème, produit posé sur une grande vague chocolat
        fond = f'<rect width="{W}" height="{H}" fill="{CR}"/>'
        vagues = (f'<path id="vague-chocolat" fill="{CH}" d="M0 590C350 500 800 640 1250 550C1560 488 1780 455 1920 420V1080H0Z"/>'
                  f'<path id="lisere" fill="none" stroke="{CA}" stroke-width="9" '
                  f'd="M0 562C350 472 800 612 1250 522C1560 460 1780 427 1920 392"/>'
                  f'<path id="vague-basse" fill="{CF}" fill-opacity="0.55" d="M0 960C400 880 900 1040 1300 950C1600 885 1800 840 1920 810V1080H0Z"/>')
        encre, encre_acc, cat_fond, cat_encre = CH, CUF, CH, CR
        halo, encre_mention, py = True, CR, 805

    ph, pw, phh = produit(nom, 800, py, 1480, 520, halo=halo, halo_k=(0.6, 0.24))
    textes = (etiquette(1040, 68, cat, cat_fond, cat_encre, ancre="middle")
              + '<g id="titre">' + text(1040, 298, lignes[0], min(196, 1480 / (len(lignes[0]) * K_IMPACT)), encre) + '</g>')
    acc_size = 56
    wa = larg(accroche, acc_size, K_EROIKA)
    textes += ('<g id="accroche">'
               + text(1040, 398, accroche, acc_size, encre_acc, font=HEROICA, italic=True, bold=True)
               + tirets(1040 - wa / 2 - 26, 380, "g", encre_acc, k=0.36)
               + tirets(1040 + wa / 2 + 26, 380, "d", encre_acc, k=0.36) + '</g>')
    prix_g = ovale(1640, 935, 245, 118, prix, False)
    if etq:
        prix_g += promo(1500, 790, etq)
    logo_g = logo(50, 34, 176) + mention(28, 1058, encre_mention, "start")

    return "\n".join([
        f'<g id="FOND">{fond}</g>',
        f'<g id="VAGUES">{vagues}</g>',
        f'<g id="PHOTOS">{ph}</g>',
        f'<g id="TEXTES">{textes}</g>',
        f'<g id="PRIX">{prix_g}</g>',
        f'<g id="LOGO_MENTIONS">{logo_g}</g>',
    ])


def main():
    n_cote = n_large = 0
    for i, p in enumerate(PANNEAUX, 1):
        nom, lignes = p[0], p[2]
        if p[6] == "large":
            body = panneau_large(p, ("chocolat", "creme")[n_large % 2])
            n_large += 1
        else:
            theme = "chocolat" if nom in FROID else ("chocolat", "creme")[n_cote % 2]
            body = panneau_cote(p, theme, droite=(n_cote // 2) % 2 == 0)
            n_cote += 1
        out = HERE / f"galzin-ecran-{i:02d}-{nom}.svg"
        out.write_text(svg_px(body, f"Galzin - Écran 1920x1080 - {' '.join(lignes).title()}"), encoding="utf-8")
        print(out.name, f"{out.stat().st_size / 1e6:.1f} Mo")


if __name__ == "__main__":
    main()

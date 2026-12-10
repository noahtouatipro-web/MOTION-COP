#!/usr/bin/env python3
"""Écrans « offres » Galzin — 6 panneaux 1920 × 1080 px, refaits à l'identique en SVG modifiables.

    python3 build.py            -> écrit les 6 SVG à côté de ce fichier

Pour changer un tarif : modifier le dictionnaire PRIX ci-dessous puis relancer.
Dans Illustrator, tous les prix et les textes en Impact / Arial restent de vrais textes.
Les titres manuscrits ou fantaisie (polices d'origine inconnues) sont des tracés vectoriels
(traces.json, produits par outils/vectoriser.py à partir des panneaux d'origine du dossier reference/).
"""
import base64, json, os, sys
from html import escape

ICI = os.path.dirname(os.path.abspath(__file__))
W, H = 1920, 1080

# ------------------------------------------------------------------ TARIFS 2026
PRIX = {
    # panneau 1 — carte des cafés (colonne « NOUVEAUX TARIFS »)
    "cafe": "1.65", "cafe_deca": "1.65", "cafe_noisette": "1.75", "cafe_double": "2.55",
    "cafe_creme": "2.85", "chocolat_chaud": "2.35", "the_infusion": "2.90",
    "petit_dej": ("2", "60"),                 # Petit déjeuner express : café + croissant ou chocolatine
    # panneau 2 — par 4 (3 + 1 offert)
    "croissant_piece_par4": ("0", "94"),      # 3,75 € / 4 = 0,9375 €
    "croissant_les4": "3.75", "croissant_seul": "1.25",
    "chocolatine_piece_par4": ("1", "09"),    # 4,35 € / 4 = 1,0875 €
    "chocolatine_les4": "4.35", "chocolatine_seule": "1.45",
    # panneaux 3 à 5 — Prix Garantis, lots de 3
    "lot3_patisseries": ("10", "90"),         # colonne « En lot » (pas de valeur en « NOUVEAUX TARIFS »)
    "lot3_traiteur": ("9", "90"),
    "lot3_viennoiseries": ("6", "50"),
    # panneau 6 — lot de 8 viennoiseries
    "lot8_viennoiseries": ("7", "60"),
}

# ------------------------------------------------------------------ couleurs relevées sur les originaux
CREME, BRUN, NOIR, ENCRE = "#FFF7EC", "#B27C56", "#0A0006", "#241F23"
JAUNE, BEIGE, BLANC, MENTION = "#FFE9C2", "#F4DCAE", "#FFFFFF", "#2E1806"
IMPACT, ARIAL, ARIAL_BLACK = "Impact", "Arial", "Arial Black"

TRACES = json.load(open(os.path.join(ICI, "traces.json")))

DEFS = """
  <defs>
    <linearGradient id="Or" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#643A14"/><stop offset="0.025" stop-color="#CBA86E"/>
      <stop offset="0.155" stop-color="#D9BB87"/><stop offset="0.295" stop-color="#E7CC9D"/>
      <stop offset="0.435" stop-color="#F1DCAF"/><stop offset="0.575" stop-color="#F9E6BC"/>
      <stop offset="0.716" stop-color="#FCEAC2"/><stop offset="0.87" stop-color="#EDD7A8"/>
      <stop offset="0.926" stop-color="#E1C593"/><stop offset="1" stop-color="#CDAC76"/>
    </linearGradient>
    <radialGradient id="Ombre" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#000" stop-opacity="0.25"/><stop offset="0.76" stop-color="#000" stop-opacity="0.25"/>
      <stop offset="0.82" stop-color="#000" stop-opacity="0.17"/><stop offset="0.88" stop-color="#000" stop-opacity="0.10"/>
      <stop offset="0.94" stop-color="#000" stop-opacity="0.04"/><stop offset="1" stop-color="#000" stop-opacity="0"/>
    </radialGradient>
  </defs>"""


# ------------------------------------------------------------------ briques
def n(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def t(x, y, s, size, fill=NOIR, anchor="middle", font=IMPACT, rot=None, weight=None):
    """Vrai texte : (x, y) = point d'ancrage sur la ligne de base."""
    a = f' font-weight="{weight}"' if weight else ""
    a += f' transform="rotate({rot} {n(x)} {n(y)})"' if rot else ""
    return (f'<text x="{n(x)}" y="{n(y)}" text-anchor="{anchor}" font-family="{font}" '
            f'font-size="{n(size)}" fill="{fill}"{a}>{escape(str(s), quote=False)}</text>')


def trace(nom, fill, id=None):
    return f'<path id="{id or nom}" fill="{fill}" fill-rule="evenodd" d="{TRACES[nom]}"/>'


def img(fichier, id, x, y, w, h):
    """Image intégrée au SVG (base64) : le fichier s'ouvre seul dans Illustrator, sans lien externe."""
    if "--sans-photos" in sys.argv and not fichier.startswith("fond"):   # option de mise au point
        return ""
    mime = "image/jpeg" if fichier.endswith(".jpg") else "image/png"
    d = base64.b64encode(open(os.path.join(ICI, "images", fichier), "rb").read()).decode()
    return (f'<image id="{id}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" preserveAspectRatio="none" '
            f'xlink:href="data:{mime};base64,{d}"/>')


def fond(x_haut, x_bas, extra=""):
    """Fond crème à motifs (image) + grand aplat brun en biais à droite."""
    return (f'<g id="FOND">{img("fond-motifs.jpg", "fond-motifs", 0, 0, W, H)}'
            f'<polygon id="aplat-brun" points="{n(x_haut)},0 {W},0 {W},{H} {n(x_bas)},{H}" fill="{BRUN}"/>{extra}</g>')


def ombre(cx, cy, r):
    """Ombre douce sous un rond doré (dégradé radial, pas de filtre : compatible Illustrator)."""
    k = r / 219.5
    return f'<circle cx="{n(cx - 8 * k)}" cy="{n(cy + 26 * k)}" r="{n(r + 44 * k)}" fill="url(#Ombre)"/>'


def rond_or(cx, cy, r, anneau=None, id="rond-or"):
    """Rond doré ; anneau = (rayon extérieur, rayon intérieur) du filet blanc."""
    s = f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}" fill="url(#Or)"/>'
    if anneau:
        s += (f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(anneau[0])}" fill="{BLANC}"/>'
              f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(anneau[1])}" fill="url(#Or)"/>')
    return f'<g id="{id}">{s}</g>'


def mention(texte):
    return t(1906, 1056, texte, 19, BLANC, "start", ARIAL, rot=-90)


def arche():
    return (f'<g id="ARCHE"><ellipse cx="973.5" cy="1072.5" rx="390" ry="155.5" fill="{BEIGE}"/>'
            f'{trace("fait_par_nous", ENCRE)}</g>')


def svg(titre, corps):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n  <title>{escape(titre)}</title>{DEFS}\n'
            + "\n".join(corps) + "\n</svg>\n")


def euro(p):          # "1.65" -> "1.65€" (même écriture que sur les panneaux d'origine)
    return f"{p}€"


# ------------------------------------------------------------------ 1. Café
def panneau_1():
    lignes = [("Café", "cafe", 618, 213, 743), ("Café déca", "cafe_deca", 676, 337, 742),
              ("Café noisette", "cafe_noisette", 737, 415, 747), ("Café double", "cafe_double", 794, 384, 747),
              ("Café crème", "cafe_creme", 852, 372, 746), ("Chocolat chaud", "chocolat_chaud", 910, 471, 750),
              ("Thé ou infusion", "the_infusion", 967, 462, 742)]
    carte, base_prix = [], [633.5, 691.2, 749.2, 806.2, 864.2, 921.2, 979.2]
    for (nom, cle, y, x0, x1), yp in zip(lignes, base_prix):
        carte.append(t(96.5, y, nom, 57.5, ENCRE, "start"))
        carte.append(f'<line x1="{x0}" y1="{y - 4.5}" x2="{x1}" y2="{y - 4.5}" stroke="{ENCRE}" stroke-width="9" '
                     f'stroke-dasharray="8 2.44"/>')
        carte.append(t(774.5, yp, euro(PRIX[cle]), 57.5, ENCRE, "start"))
    e, c = PRIX["petit_dej"]
    return svg("Galzin — écran Café / Petit déjeuner", [
        fond(975.5, 1151.9),
        '<g id="PHOTOS">' + img("tasse-cafe.png", "tasse-cafe", *TASSE)
                                   + img("croissant.png", "croissant", *CROISSANT_P1) + '</g>',
        f'<g id="TITRES">{trace("p1_grains", ENCRE)}{trace("p1_cafe", ENCRE)}{trace("p1_sur_place", ENCRE)}</g>',
        '<g id="CARTE">' + "".join(carte) + '</g>',
        f'<g id="PETIT_DEJEUNER">{trace("p1_petit_dej", JAUNE)}'
        + t(1476, 361, "Café", 156, BLANC)
        + f'<path id="plus" fill="{BLANC}" d="M1242 388h19v27h27v19h-27v27h-19v-27h-27v-19h27z"/>'
        + trace("p1_croissant_ou_chocolatine", BLANC)
        + f'<rect id="filet" x="1208" y="656" width="539" height="2" fill="{BLANC}"/></g>',
        '<g id="PRIX"><ellipse id="ovale-or" cx="1484.5" cy="859.5" rx="246.5" ry="147.5" fill="url(#Or)"/>'
        + t(1393, 963, e, 271.5) + t(1557.5, 882.4, f"€{c}", 117.5) + '</g>',
        f'<g id="MENTIONS">{mention("Photo non contractuelle")}</g>',
    ])


# ------------------------------------------------------------------ 2. Croissant / Chocolatine par 4
def panneau_2():
    def bloc(cx, e, c, les4, id, dx):     # dx : décalages relevés (gros chiffre, centimes, « pièce », « soit… »)
        return (f'<g id="{id}">' + rond_or(cx, 549.5, 219.5, (215.6, 212.8))
                + t(cx + dx[0], 603, e, 219) + t(cx + dx[1], 555.2, f"€{c}", 137)
                + t(cx + dx[2], 604, "pièce", 49.6) + t(cx + dx[3], 659.3, f"soit {euro(les4)} les 4", 51.5) + '</g>')
    c1, c2 = PRIX["croissant_piece_par4"], PRIX["chocolatine_piece_par4"]
    return svg("Galzin — écran Croissant / Chocolatine par 4", [
        fond(861.5, 1058.3, f'<rect id="bande-blanche" x="0" y="412.5" width="{W}" height="235" fill="{BLANC}"/>'),
        '<g id="OMBRES">' + ombre(674.5, 549.5, 219.5) + ombre(1657.5, 549.5, 219.5) + '</g>',
        arche(),
        '<g id="PHOTOS">' + img("croissant.png", "croissant", *CROISSANT_P2)
                                   + img("chocolatine.png", "chocolatine", *CHOCOLATINE_P2) + '</g>',
        f'<g id="TITRES">{trace("p2_croissant", ENCRE)}' + t(540.5, 292, "PUR BEURRE", 69.7, BRUN)
        + trace("p2_chocolatine", BLANC) + t(1522, 291.5, "PUR BEURRE", 69.7, JAUNE) + '</g>',
        '<g id="PAR_4">' + t(203.5, 584, "PAR", 136.6) + t(371.5, 584, "4", 159.4)
        + t(1186.5, 584, "PAR", 136.6) + t(1354.5, 584, "4", 159.4) + '</g>',
        '<g id="PRIX">' + bloc(674.5, *c1, PRIX["croissant_les4"], "prix-croissant", (-109, 53, 33, 2.5))
        + bloc(1657.5, *c2, PRIX["chocolatine_les4"], "prix-chocolatine", (-102, 56, 47.5, 0.5)) + '</g>',
        '<g id="OFFRE">' + t(287, 713.2, "3+1 OFFERT", 59.5, BRUN)
        + t(78, 753, f"Le croissant vendu seul {euro(PRIX['croissant_seul'])}", 35.4, BRUN, "start")
        + t(1236.5, 713.2, "3+1 OFFERTE", 59.5, JAUNE)
        + t(1015, 753, f"La chocolatine vendue seule {euro(PRIX['chocolatine_seule'])}", 35.4, JAUNE, "start") + '</g>',
        f'<g id="MENTIONS">{mention("Photos non contractuelles")}</g>',
    ])


# ------------------------------------------------------------------ 3–5. Prix Garantis (lots de 3)
def panneau_garantis(no, cle, sur, l1, cx1, sujet):
    e, c = PRIX[cle]
    if len(e) == 1:        # « 9.90€ » : mise en page d'origine
        cxe = 353 if e == "6" else 349
        prix = t(cxe, 397.2, e, 281.5) + t(620, 398, f".{c}€", 222.8)
    else:                  # « 10.90€ » : même bloc, réduit pour tenir dans le rond
        prix = t(376.7, 382, e, 242) + t(653, 382.6, f".{c}€", 191.6)
    return svg(f"Galzin — écran Prix Garantis {sujet}", [
        fond(860.5, 1057.8),
        '<g id="ROND">' + rond_or(535.5, 483.5, 427.5, id="grand-rond-or")
        + f'<circle id="pastille-3" cx="245" cy="525" r="106" fill="{BLANC}"/>{trace("trois", NOIR)}'
        + trace(f"p{no}_produit", NOIR, "produit") + t(627, 629, "au choix", 88.6)
        + f'<rect id="cartouche" x="279" y="678" width="550" height="99" fill="{BRUN}"/>{trace(sur, BLANC)}</g>',
        '<g id="PRIX">' + prix + '</g>',
        f'<g id="FIDELITE"><rect id="bandeau-noir" x="245" y="847" width="647" height="148.5" rx="74.25" fill="{NOIR}"/>'
        f'<circle cx="249" cy="907" r="124" fill="{BLANC}"/><circle cx="244.5" cy="914.5" r="117.5" fill="{NOIR}"/>'
        + trace("cinq_pour_cent", BLANC) + trace("toujours_credites", BLANC)
        + f'<rect id="pastille-or" x="399.5" y="945.5" width="420" height="68" rx="14" fill="url(#Or)"/>'
        + trace("carte_de_fidelite", ENCRE) + '</g>',
        f'<g id="PRIX_GARANTIS">{trace(f"p{no}_g", NOIR, "g")}{trace(f"p{no}_prix_arantis", BLANC, "prix-arantis")}'
        + trace(f"p{no}_titre", NOIR, "titre") + '</g>',
        '<g id="MENTIONS">' + t(cx1, 1029.5, l1, 21.5, MENTION, font=ARIAL_BLACK)
        + t(1445, 1055, "voir en magasin", 24.5, MENTION, font=ARIAL) + '</g>',
    ])


# ------------------------------------------------------------------ 6. Lot de 8 viennoiseries
def panneau_6():
    e, c = PRIX["lot8_viennoiseries"]
    return svg("Galzin — écran 4 croissants + 4 chocolatines", [
        fond(1039.5, 1203.1),
        '<g id="OMBRES">' + ombre(1490, 519, 379.7) + '</g>',
        arche(),
        '<g id="PHOTOS">' + img("croissant.png", "croissant", *CROISSANT_P6)
                                   + img("chocolatine.png", "chocolatine", *CHOCOLATINE_P6) + '</g>',
        f'<g id="TITRES">{trace("p6_4_croissants", ENCRE)}' + t(614, 365.5, "PUR BEURRE", 69.7, BRUN)
        + trace("p6_plus", ENCRE) + trace("p6_4_chocolatines", ENCRE)
        + t(622, 739.5, "PUR BEURRE", 69.7, BRUN) + '</g>',
        '<g id="PRIX">' + rond_or(1490, 519, 379.7, (372.8, 369.6))
        + t(1296.5, 657, e, 426.3) + t(1608.5, 563.4, f"€{c}", 269.3) + t(1591.5, 724.1, "les 8", 139.3) + '</g>',
        f'<g id="MENTIONS">{mention("Photos non contractuelles")}</g>',
    ])


# ------------------------------------------------------------------ calage des photos : x, y, largeur, hauteur
# (positions relevées sur les panneaux d'origine ; croissant et chocolatine = détourages du dépôt)
TASSE = (778, 133, 264, 248)
CROISSANT_P1 = (1027, 89.7, 254.5, 202.6)
CROISSANT_P2 = (461, 835.6, 266.1, 211.8)
CHOCOLATINE_P2 = (1243, 841, 281, 198.8)
CROISSANT_P6 = (54.8, 806.3, 322, 256.4)
CHOCOLATINE_P6 = (384.7, 811.6, 347.2, 245.7)

PANNEAUX = {
    "galzin-offre-1-cafe-petit-dejeuner.svg": panneau_1,
    "galzin-offre-2-croissant-chocolatine-par-4.svg": panneau_2,
    "galzin-offre-3-prix-garantis-patisseries.svg": lambda: panneau_garantis(
        3, "lot3_patisseries", "sur_selection",
        "Pâtisseries individuelles comprises dans l’offre :", 1461.5, "Pâtisserie"),
    "galzin-offre-4-prix-garantis-produits-traiteur.svg": lambda: panneau_garantis(
        4, "lot3_traiteur", "sur_selection", "Produits traiteur compris dans l’offre :", 1445.5, "Produits traiteur"),
    "galzin-offre-5-prix-garantis-viennoiseries.svg": lambda: panneau_garantis(
        5, "lot3_viennoiseries", "sur_tout", "Viennoiseries comprises dans l’offre :", 1445, "Viennoiseries"),
    "galzin-offre-6-lot-8-viennoiseries.svg": panneau_6,
}

if __name__ == "__main__":
    dest = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--dest=")), ICI)
    for nom, fabrique in PANNEAUX.items():
        open(os.path.join(dest, nom), "w", encoding="utf-8").write(fabrique())
        print("écrit", nom)

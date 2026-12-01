"""Menu « Boissons chaudes » Galzin, 40 x 60 cm, dans la DA du menu « Boissons fraîches » 40 x 60
(bandeau chocolat ondulé, logo à gauche, titre Impact, pastille, rubriques avec filets).

Usage : python3 build-40x60.py  ->  galzin-menu-boissons-chaudes-40x60.svg (à ouvrir dans Illustrator).
Dessiné sur la grille du PDF de référence (1133,86 x 1700,79 pt) puis mis à l'échelle 40 x 60 cm.
Produit chaud : la pastille et les rubriques passent du turquoise à l'orange-rouge.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, HEROICA, svg, text, image  # noqa: E402

W, H = 4000, 6000              # 40 x 60 cm
GW, GH = 1133.86, 1700.79      # grille du PDF de référence
K = W / GW
CH, CREME, CARAMEL, ORANGE = C["chocolat"], C["creme"], C["caramel"], "#E8721D"
FILET = "#E2C49E"
X0, X1 = 398.6, 1100.6         # colonne de la carte

CARTE = [
    ("CAFÉS", [("Café", "1,60€"), ("Déca", "1,60€"), ("Café double", "2,50€"),
               ("Déca double", "2,50€"), ("Café crème", "2,80€"), ("Cappuccino", "2,80€")]),
    ("CHOCOLATS", [("Petit chocolat chaud", "2,30€"), ("Grand chocolat chaud", "2,80€")]),
    ("THÉS & INFUSIONS", [("Thés et infusions", "2,80€")]),
]

VAGUE_HAUT = "C974.3 296.7 841.4 234.7 664.3 259.1C476.1 285.6 276.8 310 0 272.4"
VAGUE_BAS = "C221.4 1600.9 420.7 1654.1 664.3 1627.5C885.7 1603.2 996.4 1578.8 1133.86 1589.9"


def carte():
    o = []
    y = 420                                    # filet de la première rubrique
    taille, pas = 42, 84
    for titre, lignes in CARTE:
        g = [text(X0, y - 22, titre, 52, ORANGE, IMPACT, "start"),
             f'<path d="M{X0} {y}H{X1}" stroke="{ORANGE}" stroke-width="3.9"/>']
        y += 86 - pas
        for nom, prix in lignes:
            y += pas
            g.append(f'<g id="ligne-{nom.lower().replace(" ", "-")}">'
                     + text(X0, y - 21, nom, taille, CH, HEROICA, "start", bold=True)
                     + text(X1, y - 21, prix, taille, CH, HEROICA, "end", bold=True)
                     + f'<path d="M{X0} {y}H{X1}" stroke="{FILET}" stroke-width="1.8"/></g>')
        o.append(f'<g id="rubrique-{titre.split()[0].lower()}">' + "".join(g) + '</g>')
        y += 145
    return '<g id="CARTE">' + "".join(o) + '</g>'


def menu():
    L = [f'<g id="FOND"><rect width="{GW}" height="{GH}" fill="{CREME}"/></g>']
    # photo café en colonne à gauche, fondue dans le crème à droite, glissée sous les vagues
    L.append('<defs><clipPath id="ClipPhoto"><rect x="0" y="230" width="400" height="1420"/></clipPath>'
             f'<linearGradient id="FonduCreme" x1="0" y1="0" x2="1" y2="0">'
             f'<stop offset="0" stop-color="{CREME}" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="{CREME}" stop-opacity="1"/></linearGradient></defs>'
             '<g id="PHOTOS"><g clip-path="url(#ClipPhoto)">'
             + image(HERE / "images/photo-cafe.jpg", 0, 230, 400, 1420, 2000, id="photo-cafe").replace("meet", "slice")
             + '</g>'
             + '<rect id="fondu-photo" x="255" y="230" width="146" height="1420" fill="url(#FonduCreme)"/></g>')
    L.append('<g id="VAGUES">'
             f'<path d="M0 0H{GW}V245.8{VAGUE_HAUT}Z" fill="{CH}"/>'
             f'<path d="M{GW} 259.1C974.3 310 841.4 248 664.3 272.4C476.1 298.9 276.8 323.3 0 285.7" '
             f'fill="none" stroke="{CARAMEL}" stroke-width="7.75"/>'
             f'<path d="M0 1631.9{VAGUE_BAS}V{GH}H0Z" fill="{CH}"/>'
             f'<path d="M0 1618.6C221.4 1587.6 420.7 1640.8 664.3 1614.2C885.7 1589.9 996.4 1565.5 {GW} 1576.6" '
             f'fill="none" stroke="{CARAMEL}" stroke-width="7.75"/></g>')
    L.append('<g id="TEXTES">'
             + text(708, 187, "BOISSONS", 166, CREME, IMPACT)
             + '<g id="pastille-chaudes" transform="rotate(-3 908 273)">'
               '<rect x="715" y="204" width="386" height="138" rx="30" fill="url(#OrangeRouge)"/>'
             + text(908, 303, "chaudes", 94, CREME, HEROICA, italic=True, bold=True) + '</g>'
             + carte() + '</g>')
    L.append('<g id="LOGO_MENTIONS">'
             + image(HERE / "images/galzin-logo.png", 40, 30, 214, 214, 1700, id="galzin-logo")
             + text(GW / 2, 1672, "Dans la limite des stocks disponibles · Photos non contractuelles",
                    17, CREME, HEROICA, italic=True, bold=True) + '</g>')
    body = f'<g transform="scale({K:.6f})">' + "\n".join(L) + '</g>'
    return svg(W, H, body, "Galzin - Menu boissons chaudes 40x60")


if __name__ == "__main__":
    s = menu()
    (HERE / "galzin-menu-boissons-chaudes-40x60.svg").write_text(s, encoding="utf-8")
    print(f"{len(s) / 1e6:.1f} Mo")

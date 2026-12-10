"""Flyer A4 « Nos gourmandises de Noël » (charte Galzin), pour l'office de tourisme (porte-vues + site).

Usage : python3 build.py  ->  galzin-flyer-fetes-gourmandises-A4.svg (1 unité = 0,1 mm, 210 x 297 mm).
Produit vedette : bûche pralinée 4-6 personnes, 12,90 €. Les autres familles sont dans AUSSI.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, HEROICA, svg, text, logo, image, ovale_prix, tirets  # noqa: E402

W, H = 2100, 2970
M = W / 2
CH, CR, CA, CU, RG = C["chocolat"], C["creme"], C["caramel"], "#F1C680", C["rouge"]
AUSSI = ["PAINS SPÉCIAUX", "ENTREMETS", "MIGNARDISES", "PETITS FOURS"]


def etoile(cx, cy, r, fill):
    k = r * 0.22
    return (f'<path fill="{fill}" d="M{cx} {cy - r}L{cx + k} {cy - k}L{cx + r} {cy}L{cx + k} {cy + k}'
            f'L{cx} {cy + r}L{cx - k} {cy + k}L{cx - r} {cy}L{cx - k} {cy - k}Z"/>')


def slab(y, t, size, fill, italic=False):
    return text(M, y, t, size, fill, HEROICA, italic=italic, bold=True)


def flyer():
    pills = ""
    for i, t in enumerate(AUSSI):
        x, y = 150 + (i % 2) * 920, 2490 + (i // 2) * 150
        pills += f'<rect x="{x}" y="{y}" width="880" height="126" rx="63" fill="{CH}"/>' + text(x + 440, y + 93, t, 84, CR)
    return "\n".join([
        f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/>'
        f'<path fill="url(#OrangeRouge)" d="M0 0H{W}V1250C1400 1410 600 1200 0 1340Z"/></g>',
        f'<g id="VAGUES"><path fill="none" stroke="{CU}" stroke-width="12" d="M0 1270C600 1130 1400 1340 {W} 1180"/></g>',
        '<g id="ETOILES">' + etoile(200, 420, 80, CU) + etoile(1900, 400, 70, CU) + etoile(1930, 1010, 56, CU)
        + etoile(170, 1040, 44, CU) + '</g>',
        '<g id="TEXTES_TITRE">'
        + slab(470, "Pour vos fêtes de fin d'année", 92, CR, True)
        + text(M, 700, "NOS GOURMANDISES", 200, CR)
        + text(M, 1040, "DE NOËL", 300, CR)
        + '</g>',
        '<g id="PHOTOS">' + image(HERE / "images/buche-pralinee.png", 450, 1100, 1300, 850, 1300) + '</g>',
        '<g id="PRIX">' + ovale_prix(390, 1420, 310, 190, "12,90€", size=140, rot=-8) + '</g>',
        '<g id="TEXTES">'
        + text(M, 2185, "BÛCHE PRALINÉE", 160, CH)
        + slab(2265, "Génoise moelleuse roulée, crème légère au praliné", 58, CH)
        + slab(2340, "Pour 4 à 6 personnes", 58, CA, True)
        + tirets(M - 560, 2428, "g", CA, 0.6) + tirets(M + 560, 2428, "d", CA, 0.6)
        + slab(2448, "Et aussi, pour vos tables de fête", 60, CH)
        + pills
        + slab(2880, "À commander en boutique ou sur galzin.fr", 64, RG, True)
        + '</g>',
        '<g id="LOGO_MENTIONS">' + logo(M - 160, 40, 320)
        + text(M, 2945, "Photo non contractuelle", 34, CA, HEROICA, italic=True, bold=True) + '</g>'])


if __name__ == "__main__":
    (HERE / "galzin-flyer-fetes-gourmandises-A4.svg").write_text(
        svg(W, H, flyer(), "Galzin - Flyer gourmandises de Noël A4"), encoding="utf-8")

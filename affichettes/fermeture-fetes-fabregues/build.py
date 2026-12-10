"""Affiche A4 « Fermeture des fêtes » du restaurant Galzin de Fabrègues (charte Galzin).

Usage : python3 build.py  ->  galzin-fermeture-fetes-fabregues-A4.svg (1 unité = 0,1 mm, 210 x 297 mm).
Les dates sont dans DATES : à changer ici pour une autre fermeture.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, HEROICA, svg, text, logo, tirets  # noqa: E402

W, H = 2100, 2970
CH, CR, CA, CU = C["chocolat"], C["creme"], C["caramel"], "#F1C680"
DATES = ("DU LUNDI 21 DÉCEMBRE", "AU LUNDI 4 JANVIER")


def etoile(cx, cy, r, fill):
    """Étoile à 4 branches (scintillement de fêtes), 100 % vectorielle."""
    k = r * 0.22
    return (f'<path fill="{fill}" d="M{cx} {cy - r}L{cx + k} {cy - k}L{cx + r} {cy}L{cx + k} {cy + k}'
            f'L{cx} {cy + r}L{cx - k} {cy + k}L{cx - r} {cy}L{cx - k} {cy - k}Z"/>')


def affiche():
    L = [f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/></g>']
    L.append(
        '<g id="VAGUES">'
        f'<path fill="{CH}" d="M0 0H{W}V400C1600 500 1000 340 520 450C300 500 120 505 0 480Z"/>'
        f'<path fill="none" stroke="{CA}" stroke-width="12" d="M0 540C120 565 300 560 520 510C1000 400 1600 560 {W} 460"/>'
        f'<path fill="none" stroke="{CA}" stroke-width="12" d="M0 2270C600 2130 1400 2340 {W} 2180"/>'
        f'<path fill="{CH}" d="M0 2340C600 2200 1400 2410 {W} 2250V{H}H0Z"/>'
        '</g>')
    L.append('<g id="ETOILES">'
             + etoile(150, 1080, 72, CA) + etoile(1950, 1080, 72, CA)
             + etoile(230, 2460, 56, CU) + etoile(1870, 2440, 64, CU) + etoile(1700, 2850, 34, CU) + etoile(420, 2840, 30, CU)
             + '</g>')
    L.append(
        '<g id="TEXTES">'
        + text(1250, 150, "Votre restaurant", 84, CU, HEROICA, italic=True, bold=True)
        + text(1250, 320, "GALZIN FABRÈGUES", 150, CR)
        + text(W / 2, 910, "ON FERME", 370, CH)
        + text(W / 2, 1150, "POUR LES FÊTES !", 185, CH)
        + f'<g transform="rotate(-2 {W / 2} 1480)"><rect x="150" y="1250" width="1800" height="470" rx="70" '
          f'fill="url(#OrangeRouge)"/></g>'
        + text(W / 2, 1440, DATES[0], 150, CR, rot=-2)
        + text(W / 2, 1640, DATES[1], 150, CR, rot=-2)
        + tirets(W / 2 - 880, 1910, "g", CA) + tirets(W / 2 + 880, 1910, "d", CA)
        + text(W / 2, 1940, "De notre côté, on se repose un peu…", 80, CH, HEROICA, bold=True)
        + text(W / 2, 2045, "histoire de vous mijoter des plats", 80, CH, HEROICA, bold=True)
        + text(W / 2, 2150, "encore meilleurs à la rentrée !", 80, CH, HEROICA, bold=True)
        + text(W / 2, 2520, "Toute l'équipe vous souhaite", 96, CR, HEROICA, italic=True, bold=True)
        + text(W / 2, 2710, "DE MERVEILLEUSES FÊTES", 160, CU)
        + text(W / 2, 2850, "de fin d'année !", 96, CR, HEROICA, italic=True, bold=True)
        + '</g>')
    L.append('<g id="LOGO_MENTIONS">' + logo(70, 40, 380) + '</g>')
    return svg(W, H, "\n".join(L), "Galzin Fabrègues - Fermeture des fêtes A4")


if __name__ == "__main__":
    (HERE / "galzin-fermeture-fetes-fabregues-A4.svg").write_text(affiche(), encoding="utf-8")

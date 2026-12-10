"""Trois autres pistes pour l'affiche A4 « Fermeture des fêtes » de Galzin Fabrègues.

Usage : python3 propositions.py
  -> galzin-fermeture-fetes-fabregues-A4-piste-2-pancarte.svg
  -> galzin-fermeture-fetes-fabregues-A4-piste-3-sieste.svg
  -> galzin-fermeture-fetes-fabregues-A4-piste-4-voeux.svg
  -> apercus/_planche.svg (les 4 pistes côte à côte, pour l'aperçu)
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, HEROICA, svg, text, logo, tirets  # noqa: E402
from build import DATES, etoile, affiche  # noqa: E402,F401

W, H = 2100, 2970
M = W / 2
CH, CF, CR, CA, CU, RG = C["chocolat"], C["chocolat_fonce"], C["creme"], C["caramel"], "#F1C680", C["rouge"]


def slab(y, t, size, fill, italic=False, x=M):
    return text(x, y, t, size, fill, HEROICA, italic=italic, bold=True)


def pancarte():
    """Piste 2 : fond chocolat, pancarte « FERMÉ » suspendue comme sur une porte de boutique."""
    return "\n".join([
        f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CH}"/></g>',
        '<g id="ETOILES">' + etoile(230, 520, 70, CA) + etoile(1880, 600, 56, CA) + etoile(1900, 2480, 60, CA)
        + etoile(210, 2560, 44, CA) + '</g>',
        f'<g id="PANCARTE" transform="rotate(-3 {M} 1250)">'
        f'<path fill="none" stroke="{CU}" stroke-width="14" stroke-linecap="round" d="M420 790L{M} 500L1680 790"/>'
        f'<circle cx="{M}" cy="500" r="26" fill="{CU}"/>'
        f'<rect x="200" y="760" width="1700" height="1000" rx="70" fill="{CR}" stroke="{CF}" stroke-width="16"/>'
        f'<rect x="250" y="810" width="1600" height="900" rx="44" fill="none" stroke="{CA}" stroke-width="8"/>'
        + text(M, 1330, "FERMÉ", 440, RG)
        + text(M, 1530, "POUR LES FÊTES", 160, CH)
        + slab(1650, "Votre restaurant Galzin Fabrègues", 68, CA, True)
        + '</g>',
        '<g id="TEXTES">'
        + text(M, 2050, DATES[0], 150, CU) + text(M, 2230, DATES[1], 150, CU)
        + slab(2430, "On range les fourneaux,", 80, CR) + slab(2530, "on sort les cotillons !", 80, CR)
        + slab(2740, "Toute l'équipe vous souhaite", 70, CU, True)
        + slab(2830, "de merveilleuses fêtes de fin d'année.", 70, CU, True)
        + '</g>',
        '<g id="LOGO_MENTIONS">' + logo(M - 170, 60, 340) + '</g>'])


def sieste():
    """Piste 3 : fond crème, humour « nos fourneaux font la sieste » avec les Z z z."""
    return "\n".join([
        f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/></g>',
        '<g id="VAGUES">'
        f'<path fill="{CH}" d="M0 0H{W}V380C1600 470 1000 320 520 420C300 465 120 470 0 450Z"/>'
        f'<path fill="none" stroke="{CA}" stroke-width="12" d="M0 505C120 525 300 520 520 475C1000 375 1600 525 {W} 435"/>'
        f'<path fill="none" stroke="{CA}" stroke-width="12" d="M0 2440C600 2300 1400 2510 {W} 2350"/>'
        f'<path fill="{CH}" d="M0 2510C600 2370 1400 2580 {W} 2420V{H}H0Z"/>'
        '</g>',
        '<g id="TEXTES">'
        + slab(105, "Votre restaurant", 70, CU, True, 1250) + text(1250, 300, "GALZIN FABRÈGUES", 150, CR)
        + text(760, 890, "CHUT…", 300, CA)
        + text(1330, 860, "Z", 190, CH, rot=-8) + text(1560, 740, "Z", 140, CH, rot=-8) + text(1740, 650, "Z", 100, CH, rot=-8)
        + text(M, 1160, "NOS FOURNEAUX", 230, CH) + text(M, 1410, "FONT LA SIESTE", 230, CH)
        + slab(1570, "Votre restaurant sera fermé", 84, CH)
        + f'<g transform="rotate(-2 {M} 1860)"><rect x="150" y="1650" width="1800" height="430" rx="70" '
          f'fill="url(#OrangeRouge)"/></g>'
        + text(M, 1820, DATES[0], 140, CR, rot=-2) + text(M, 2000, DATES[1], 140, CR, rot=-2)
        + tirets(M - 880, 2240, "g", CA) + tirets(M + 880, 2240, "d", CA)
        + slab(2220, "Eux aussi ont bien mérité leurs vacances…", 70, CH)
        + slab(2315, "On revient en pleine forme !", 70, CH)
        + slab(2635, "Toute l'équipe vous souhaite", 80, CR, True)
        + text(M, 2815, "DE MERVEILLEUSES FÊTES", 140, CU)
        + slab(2915, "de fin d'année !", 72, CR, True)
        + '</g>',
        '<g id="LOGO_MENTIONS">' + logo(70, 30, 360) + '</g>'])


def voeux():
    """Piste 4 (retenue) : carte de vœux rouge de Noël ; le restaurant ferme, la boulangerie reste ouverte."""
    return "\n".join([
        f'<g id="FOND"><rect width="{W}" height="{H}" fill="url(#OrangeRouge)"/></g>',
        '<g id="VAGUES">'
        f'<path fill="none" stroke="{CU}" stroke-width="12" d="M0 1560C600 1420 1400 1630 {W} 1470"/>'
        f'<path fill="{CR}" d="M0 1630C600 1490 1400 1700 {W} 1540V{H}H0Z"/>'
        '</g>',
        '<g id="ETOILES">' + etoile(200, 470, 80, CU) + etoile(1900, 440, 70, CU)
        + etoile(260, 1180, 60, CU) + etoile(1850, 1200, 76, CU) + etoile(1700, 1350, 34, CU) + '</g>',
        '<g id="TEXTES">'
        + slab(505, "Toute l'équipe vous souhaite", 100, CR, True)
        + text(M, 725, "DE MERVEILLEUSES", 200, CR)
        + text(M, 1240, "FÊTES", 430, CR)
        + slab(1390, "de fin d'année !", 110, CU, True)
        + slab(1790, "Votre restaurant Galzin Fabrègues", 84, CH)
        + text(M, 2050, "SERA FERMÉ", 205, RG)
        + text(M, 2205, DATES[0], 130, CH) + text(M, 2350, DATES[1], 130, CH)
        + tirets(M - 850, 2520, "g", CA) + tirets(M + 850, 2520, "d", CA)
        + slab(2500, "En cuisine, on se repose un peu…", 66, CH, True)
        + slab(2590, "pour mieux vous régaler à la rentrée !", 66, CH, True)
        + f'<rect x="150" y="2690" width="1800" height="190" rx="95" fill="{CH}"/>'
        + text(M, 2822, "LA BOULANGERIE RESTE OUVERTE !", 104, CR)
        + '</g>',
        '<g id="LOGO_MENTIONS">' + logo(M - 170, 50, 340) + '</g>'])


PISTES = {"piste-2-pancarte": pancarte, "piste-3-sieste": sieste, "piste-4-voeux": voeux}

if __name__ == "__main__":
    corps = []
    for nom, f in PISTES.items():
        b = f()
        corps.append(b)
        (HERE / f"galzin-fermeture-fetes-fabregues-A4-{nom}.svg").write_text(
            svg(W, H, b, f"Galzin Fabrègues - Fermeture des fêtes A4 ({nom})"), encoding="utf-8")
    pl = [f'<rect width="{3 * W + 400}" height="{H + 200}" fill="#DDDDDD"/>']
    pl += [f'<g transform="translate({100 + i * (W + 100)} 100)">{b}</g>' for i, b in enumerate(corps)]
    (HERE / "apercus/_planche.svg").write_text(svg(3 * W + 400, H + 200, "\n".join(pl), "planche"), encoding="utf-8")

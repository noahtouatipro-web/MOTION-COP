"""Flyer A4 « Nos bûches de Noël » version Palavas : bûches détourées, coupon code promo, QR code, teaser janvier.

Usage : python3 build_palavas.py  ->  galzin-flyer-buches-noel-palavas-A4.svg (1 unité = 0,1 mm, 210 x 297 mm).
Noms et photos repris de galzin.fr (catégorie Noël, déc. 2026). Sans tarifs (demande client). Code promo dans CODE.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, HEROICA, svg, text, logo, image  # noqa: E402
from build_buches import qr, etoile, slab  # noqa: E402

W, H = 2100, 2970
CH, CF, CR, SA, CA, CU = C["chocolat"], C["chocolat_fonce"], C["creme"], C["sable"], C["caramel"], "#F1C680"
CODE = "GALZIN-LOVE-PALAVAS-2026"
BUCHES = [  # (photo, nom, parts, prix, nouveau)
    ("BUCHE_3choco", "3 CHOCOLATS", "6/8 personnes", "27,50€", False),
    ("BUCHE_Casse-noisette", "CASSE-NOISETTE", "6/8 personnes", "27,50€", False),
    ("BUCHE_citron-pistache", "CITRON PISTACHE", "6/8 personnes", "27,50€", False),
    ("BUCHE_coeur-hiver", "CŒUR D'HIVER", "6/8 personnes", "27,50€", False),
    ("BUCHE_creme-des-bois", "CRÈME DES BOIS", "6/8 personnes", "27,50€", False),
    ("buche-pralinee", "PRALINÉE", "4/6 personnes", "12,90€", True),
]


def coeur(cx, cy, s, fill):
    return (f'<path fill="{fill}" d="M{cx} {cy + .45 * s:.0f}C{cx - .9 * s:.0f} {cy - .1 * s:.0f} {cx - .45 * s:.0f} '
            f'{cy - .75 * s:.0f} {cx} {cy - .25 * s:.0f}C{cx + .45 * s:.0f} {cy - .75 * s:.0f} {cx + .9 * s:.0f} '
            f'{cy - .1 * s:.0f} {cx} {cy + .45 * s:.0f}Z"/>')


def coupon(encoche=CR):
    """Ticket orange-rouge à encoches : « GALZIN ♥ PALAVAS » + le code promo."""
    return (f'<g id="COUPON" transform="rotate(-2 {W / 2} 2080)">'
            f'<rect x="130" y="1880" width="1840" height="400" rx="40" fill="url(#OrangeRouge)"/>'
            f'<circle cx="130" cy="2080" r="52" fill="{encoche}"/><circle cx="1970" cy="2080" r="52" fill="{encoche}"/>'
            f'<path d="M760 1905V2255" fill="none" stroke="{CR}" stroke-width="8" stroke-dasharray="24 20"/>'
            + text(445, 2010, "GALZIN", 110, CR) + coeur(445, 2085, 110, CR) + text(445, 2245, "PALAVAS", 110, CR)
            + slab(1365, 1975, "Parce qu'on aime Palavas…", 62, CR, True)
            + f'<rect x="800" y="2010" width="1130" height="140" rx="30" fill="{CR}"/>'
            + text(1365, 2112, CODE, 82, CF)
            + slab(1365, 2203, "Code valable uniquement sur les bûches,", 40, CR)
            + slab(1365, 2252, "jusqu'au 18 décembre, sur galzin.fr", 40, CR)
            + '</g>')


ADRESSES = "12 quai Paul Cunq  ·  15 boulevard Guilhems"


def bas(vague=True):
    """Bas de page commun : teaser janvier, les 2 boulangeries de Palavas, QR code vers galzin.fr."""
    code, pas = qr(1570, 2500, 340)
    assert pas >= 4, "QR trop fin (< 0,4 mm par module)"
    v = (f'<path fill="none" stroke="{CA}" stroke-width="12" d="M0 2390C600 2290 1400 2470 {W} 2340"/>'
         + (f'<path fill="{CH}" d="M0 2450C600 2350 1400 2530 {W} 2400V{H}H0Z"/>' if vague else ""))
    return (f'<g id="BAS_VAGUE">{v}</g><g id="BAS_TEXTES">'
            + text(740, 2620, "JANVIER ARRIVE…", 130, CU)
            + slab(740, 2700, "et on vous réserve de belles surprises !", 54, CR, True)
            + f'<rect x="130" y="2752" width="1220" height="150" rx="40" fill="none" stroke="{CA}" stroke-width="6"/>'
            + text(740, 2812, "VOS 2 BOULANGERIES GALZIN À PALAVAS-LES-FLOTS", 46, CU)
            + slab(740, 2872, ADRESSES, 42, CR)
            + slab(1740, 2950, "galzin.fr", 48, CU)
            + text(40, 2955, "Photos non contractuelles", 26, CA, HEROICA, anchor="start", italic=True, bold=True)
            + f'</g><g id="QR_CODE">{code}</g>')


def flyer():
    ronds, photos, prix, noms = "", "", "", ""
    for i, (ph, nom, parts, px, nv) in enumerate(BUCHES):
        cx, cy, r = 390 + (i % 3) * 660, 790 + (i // 3) * 600, -5 if i % 2 == 0 else 5
        ronds += (f'<circle cx="{cx}" cy="{cy}" r="215" fill="{SA}"/><circle cx="{cx}" cy="{cy}" r="235" fill="none" '
                  f'stroke="{CA}" stroke-width="6" stroke-dasharray="4 22" stroke-linecap="round"/>')
        photos += image(HERE / f"images/{ph}.png", cx - 270, cy - 200, 540, 400, 700, rot=r)
        if nv:
            prix += (f'<g transform="rotate(-8 {cx - 200} {cy - 140})"><rect x="{cx - 330}" y="{cy - 185}" width="260" '
                     f'height="90" rx="45" fill="url(#OrangeRouge)"/>' + text(cx - 200, cy - 117, "NOUVEAU", 62, CR) + '</g>')
        noms += text(cx, cy + 300, nom, 62, CH) + slab(cx, cy + 350, parts, 40, CA, True)
    return "\n".join([
        f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/></g>',
        '<g id="VAGUES">'
        f'<path fill="{CH}" d="M0 0H{W}V400C1600 490 1000 340 520 440C300 485 120 490 0 470Z"/>'
        f'<path fill="none" stroke="{CA}" stroke-width="12" d="M0 525C120 545 300 540 520 495C1000 395 1600 545 {W} 455"/>'
        '</g>',
        '<g id="DECOR">' + etoile(1960, 110, 50, CU) + etoile(470, 110, 36, CU) + ronds
        + etoile(720, 1090, 34, CA) + etoile(1380, 1090, 34, CA) + '</g>',
        '<g id="PHOTOS">' + photos + '</g>',
        '<g id="PASTILLES">' + prix + '</g>',
        '<g id="TEXTES">'
        + slab(1240, 125, "Pour vos fêtes de fin d'année", 72, CU, True)
        + text(1240, 325, "NOS BÛCHES DE NOËL", 155, CR)
        + noms
        + slab(W / 2, 1815, "Et aussi : bûches tradition et bûchettes individuelles", 54, CH)
        + coupon()
        + '</g>',
        bas(),
        '<g id="LOGO_MENTIONS">' + logo(70, 30, 360) + '</g>'])


if __name__ == "__main__":
    (HERE / "galzin-flyer-buches-noel-palavas-A4.svg").write_text(
        svg(W, H, flyer(), "Galzin - Flyer bûches de Noël Palavas A4"), encoding="utf-8")

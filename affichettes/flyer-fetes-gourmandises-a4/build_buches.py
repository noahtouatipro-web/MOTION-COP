"""Flyer A4 « Nos bûches de Noël » (couleurs Galzin), pour l'office de tourisme (porte-vues + site).

Usage : python3 build_buches.py  ->  galzin-flyer-buches-noel-A4.svg (1 unité = 0,1 mm, 210 x 297 mm).
Noms, prix et photos repris de galzin.fr (catégorie Noël, déc. 2026). QR code vectoriel vers URL.
"""
import base64
import sys
from pathlib import Path

import qrcode

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, HEROICA, svg, text, logo, ovale_prix  # noqa: E402

W, H = 2100, 2970
CH, CF, CR, CA, CU = C["chocolat"], C["chocolat_fonce"], C["creme"], C["caramel"], "#F1C680"
URL = "https://www.galzin.fr"
BUCHES = [  # (photo, nom, parts, prix, nouveau)
    ("BUCHE_3choco", "3 CHOCOLATS", "6/8 personnes", "27,50€", False),
    ("BUCHE_Casse-noisette", "CASSE-NOISETTE", "6/8 personnes", "27,50€", False),
    ("BUCHE_citron-pistache", "CITRON PISTACHE", "6/8 personnes", "27,50€", False),
    ("BUCHE_coeur-hiver", "CŒUR D'HIVER", "6/8 personnes", "27,50€", False),
    ("BUCHE_creme-des-bois", "CRÈME DES BOIS", "6/8 personnes", "27,50€", False),
    ("BUCHE_pralinee", "PRALINÉE", "4/6 personnes", "12,90€", True),
]


def slab(x, y, t, size, fill, italic=False, anchor="middle"):
    return text(x, y, t, size, fill, HEROICA, anchor=anchor, italic=italic, bold=True)


def etoile(cx, cy, r, fill):
    k = r * 0.22
    return (f'<path fill="{fill}" d="M{cx} {cy - r}L{cx + k} {cy - k}L{cx + r} {cy}L{cx + k} {cy + k}'
            f'L{cx} {cy + r}L{cx - k} {cy + k}L{cx - r} {cy}L{cx - k} {cy - k}Z"/>')


def jpg(nom, x, y, s):
    d = base64.b64encode((HERE / f"images/{nom}.jpg").read_bytes()).decode()
    return f'<image id="{nom}" x="{x}" y="{y}" width="{s}" height="{s}" xlink:href="data:image/jpeg;base64,{d}"/>'


def qr(x, y, cote):
    """QR code en carrés vectoriels (fond crème, modules chocolat foncé)."""
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0)
    q.add_data(URL)
    q.make()
    m = q.get_matrix()
    p = cote / len(m)
    d = "".join(f"M{x + c * p:.1f} {y + r * p:.1f}h{p:.1f}v{p:.1f}h{-p:.1f}z"
                for r, row in enumerate(m) for c, v in enumerate(row) if v)
    return (f'<rect x="{x - 50}" y="{y - 50}" width="{cote + 100}" height="{cote + 100}" rx="40" fill="{CR}"/>'
            f'<path id="qr-galzin-fr" fill="{CF}" d="{d}"/>'), p


def flyer():
    cartes, prix = "", ""
    for i, (ph, nom, parts, px, nv) in enumerate(BUCHES):
        x, y = 105 + (i % 3) * 645, 640 + (i // 3) * 690
        cartes += (f'<g id="carte-{ph}"><rect x="{x}" y="{y}" width="600" height="630" rx="40" fill="#FFFFFF" '
                   f'stroke="{CA}" stroke-width="6"/>' + jpg(ph, x + 80, y + 14, 440)
                   + text(x + 300, y + 530, nom, 68, CH) + slab(x + 300, y + 592, parts, 42, CA, True) + '</g>')
        prix += ovale_prix(x + 470, y + 20, 150, 82, px, size=74, rot=-6)
        if nv:
            prix += (f'<g transform="rotate(-6 {x + 130} {y + 20})"><rect x="{x - 10}" y="{y - 28}" width="280" height="96" '
                     f'rx="48" fill="url(#OrangeRouge)"/>' + text(x + 130, y + 46, "NOUVEAU", 66, CR) + '</g>')
    code, pas = qr(1480, 2330, 420)
    assert pas >= 4, "QR trop fin (< 0,4 mm par module)"
    return "\n".join([
        f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/></g>',
        '<g id="VAGUES">'
        f'<path fill="{CH}" d="M0 0H{W}V430C1600 520 1000 370 520 470C300 515 120 520 0 500Z"/>'
        f'<path fill="none" stroke="{CA}" stroke-width="12" d="M0 555C120 575 300 570 520 525C1000 425 1600 575 {W} 485"/>'
        f'<path fill="none" stroke="{CA}" stroke-width="12" d="M0 2150C600 2040 1400 2230 {W} 2090"/>'
        f'<path fill="{CH}" d="M0 2215C600 2105 1400 2295 {W} 2155V{H}H0Z"/>'
        '</g>',
        '<g id="ETOILES">' + etoile(1960, 110, 50, CU) + etoile(470, 110, 36, CU) + '</g>',
        '<g id="PHOTOS">' + cartes + '</g>',
        '<g id="PRIX">' + prix + '</g>',
        '<g id="TEXTES">'
        + slab(1240, 130, "Pour vos fêtes de fin d'année", 76, CU, True)
        + text(1240, 335, "NOS BÛCHES DE NOËL", 155, CR)
        + slab(W / 2, 2055, "Et aussi : bûches tradition 24,50 €  ·  bûchettes 3,90 €", 54, CH)
        + text(690, 2500, "JANVIER ARRIVE…", 150, CU)
        + slab(700, 2610, "et on vous réserve", 76, CR, True)
        + slab(700, 2705, "de belles surprises !", 76, CR, True)
        + slab(700, 2850, "À commander en boutique ou sur galzin.fr", 46, CR)
        + text(1690, 2265, "COMMANDEZ EN LIGNE", 62, CR)
        + slab(1690, 2870, "galzin.fr", 62, CU)
        + '</g>',
        '<g id="QR_CODE">' + code + '</g>',
        '<g id="LOGO_MENTIONS">' + logo(70, 40, 370)
        + slab(700, 2930, "Photos non contractuelles", 32, CA, True) + '</g>'])


if __name__ == "__main__":
    (HERE / "galzin-flyer-buches-noel-A4.svg").write_text(
        svg(W, H, flyer(), "Galzin - Flyer bûches de Noël A4"), encoding="utf-8")

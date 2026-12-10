"""Deux autres pistes du flyer bûches « Palavas » (mêmes textes : code promo, QR, janvier, 2 adresses, sans tarifs).

Usage : python3 build_palavas_pistes.py
  -> galzin-flyer-buches-noel-palavas-A4-piste-2-chocolat.svg   fond chocolat, grand panneau crème
  -> galzin-flyer-buches-noel-palavas-A4-piste-3-vedette.svg    la bûche pralinée en vedette + 5 médaillons
"""
from build_palavas import (BUCHES, C, CA, CH, CR, CU, H, HERE, SA, W, bas, coupon, etoile, image, logo, slab, svg,
                           text)

RG = C["rouge"]


def nouveau(cx, cy, k=1.0):
    return (f'<g transform="rotate(-8 {cx} {cy})"><rect x="{cx - 130 * k:.0f}" y="{cy - 45 * k:.0f}" width="{260 * k:.0f}" '
            f'height="{90 * k:.0f}" rx="{45 * k:.0f}" fill="url(#OrangeRouge)"/>'
            + text(cx, cy + 23 * k, "NOUVEAU", 62 * k, CR) + '</g>')


def chocolat():
    """Piste 2 : fond chocolat, titre empilé à gauche, bûches posées sur un grand panneau crème ondulé."""
    photos, noms, ombres, past = "", "", "", ""
    for i, (ph, nom, parts, _px, nv) in enumerate(BUCHES):
        cx, cy, r = 390 + (i % 3) * 660, 880 + (i // 3) * 550, 4 if i % 2 == 0 else -4
        ombres += f'<ellipse cx="{cx}" cy="{cy + 175}" rx="250" ry="34" fill="{SA}"/>'
        photos += image(HERE / f"images/{ph}.png", cx - 290, cy - 215, 580, 430, 700, rot=r)
        noms += text(cx, cy + 275, nom, 62, CH) + slab(cx, cy + 322, parts, 38, CA, True)
        past += nouveau(cx - 200, cy - 110) if nv else ""
    return "\n".join([
        f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CH}"/></g>',
        '<g id="PANNEAU">'
        f'<path fill="{CR}" d="M0 640C500 540 1400 700 {W} 590V1880C1400 1990 600 1800 0 1920Z"/>'
        f'<path fill="none" stroke="{CA}" stroke-width="12" d="M0 585C500 485 1400 645 {W} 535"/>'
        '</g>',
        '<g id="DECOR">' + etoile(1560, 130, 44, CU) + etoile(1420, 420, 60, CU) + etoile(1250, 230, 30, CU) + ombres + '</g>',
        '<g id="PHOTOS">' + photos + '</g>',
        '<g id="PASTILLES">' + past + '</g>',
        '<g id="TEXTES">'
        + slab(110, 105, "Pour vos fêtes de fin d'année", 60, CU, True, "start")
        + text(110, 335, "NOS BÛCHES", 185, CR, anchor="start")
        + text(110, 535, "DE NOËL", 185, CU, anchor="start")
        + noms
        + slab(W / 2, 1835, "Et aussi : bûches tradition et bûchettes individuelles", 50, CH)
        + f'<g transform="translate(0 70)">{coupon(CH)}</g>'
        + '</g>',
        bas(vague=False),
        '<g id="LOGO_MENTIONS">' + logo(1690, 50, 350) + '</g>'])


def vedette():
    """Piste 3 : la nouvelle bûche pralinée en très grand (seule photo HD), les 5 autres en médaillons."""
    med, noms = "", ""
    for i, (ph, nom, _parts, _px, _nv) in enumerate(BUCHES[:5]):
        cx, cy = 250 + i * 400, 1650
        med += (f'<circle cx="{cx}" cy="{cy}" r="165" fill="{SA}"/><circle cx="{cx}" cy="{cy}" r="182" fill="none" '
                f'stroke="{CA}" stroke-width="6" stroke-dasharray="4 20" stroke-linecap="round"/>'
                + image(HERE / f"images/{ph}.png", cx - 195, cy - 150, 390, 300, 700, rot=-4 if i % 2 == 0 else 4))
        noms += text(cx, cy + 250, nom, 50, CH)
    return "\n".join([
        f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/></g>',
        '<g id="VAGUES">'
        f'<path fill="{CH}" d="M0 0H{W}V400C1600 490 1000 340 520 440C300 485 120 490 0 470Z"/>'
        f'<path fill="none" stroke="{CA}" stroke-width="12" d="M0 525C120 545 300 540 520 495C1000 395 1600 545 {W} 455"/>'
        '</g>',
        '<g id="DECOR">' + etoile(1960, 110, 50, CU) + etoile(470, 110, 36, CU)
        + f'<ellipse cx="1050" cy="965" rx="760" ry="330" fill="{SA}"/>'
        + etoile(230, 760, 60, CA) + etoile(1880, 700, 46, CA) + etoile(1930, 1180, 34, CA) + '</g>',
        '<g id="PHOTOS">' + image(HERE / "images/buche-pralinee.png", 490, 455, 1120, 732, 1300) + med + '</g>',
        '<g id="PASTILLES">' + nouveau(430, 620, 1.5) + '</g>',
        '<g id="TEXTES">'
        + slab(1240, 125, "Pour vos fêtes de fin d'année", 72, CU, True)
        + text(1240, 325, "NOS BÛCHES DE NOËL", 155, CR)
        + text(W / 2, 1350, "LA BÛCHE PRALINÉE", 115, CH)
        + slab(W / 2, 1415, "Génoise moelleuse roulée, crème légère au praliné  ·  4/6 personnes", 44, CA, True)
        + noms
        + f'<g transform="translate(0 70)">{coupon()}</g>'
        + '</g>',
        bas(),
        '<g id="LOGO_MENTIONS">' + logo(70, 30, 360) + '</g>'])


if __name__ == "__main__":
    for nom, f in {"piste-2-chocolat": chocolat, "piste-3-vedette": vedette}.items():
        (HERE / f"galzin-flyer-buches-noel-palavas-A4-{nom}.svg").write_text(
            svg(W, H, f(), f"Galzin - Flyer bûches de Noël Palavas A4 ({nom})"), encoding="utf-8")

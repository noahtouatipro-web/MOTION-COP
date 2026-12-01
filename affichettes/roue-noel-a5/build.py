#!/usr/bin/env python3
"""PLV vitrine A5 « La Roue de Noël » — 3 propositions (DA Noël 2026, skill galzin-noel).

usage : python3 build.py   → galzin-roue-noel-A5-prop{1,2,3}.svg
Le QR code officiel (linktr.ee/Galzincom) est dessiné en carrés vectoriels depuis `qr/qr-matrice.txt`.
1 unité = 0,1 mm (A5 = 1480 × 2100).
"""
import math
import random
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import logo  # noqa: E402

W, H = 1480, 2100
NOEL, NOEL2, NOEL3, NOEL4 = "#c8162f", "#8e0d1c", "#5a0812", "#3d050c"
CREAM, INK, BROWN2 = "#fdf0e2", "#2a1d14", "#3c1f0e"
GOLD, GOLD2, YELLOW = "#c99a4a", "#e3a35a", "#ffcc4d"
GREEN, GREEN2, RED = "#1f6b3a", "#124a27", "#e2132b"
BEBAS, CRIMSON, SCRIPT = "Bebas Neue", "Crimson Pro", "Dancing Script"
NB = " "

DEFS = f"""
  <defs>
    <radialGradient id="FondNoel" gradientUnits="userSpaceOnUse" cx="740" cy="945" r="1400">
      <stop offset="0" stop-color="{NOEL}"/><stop offset=".5" stop-color="{NOEL2}"/>
      <stop offset=".85" stop-color="{NOEL3}"/><stop offset="1" stop-color="{NOEL4}"/>
    </radialGradient>
    <radialGradient id="Rayon" gradientUnits="userSpaceOnUse" cx="740" cy="945" r="1250">
      <stop offset=".1" stop-color="#ffffff" stop-opacity=".16"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="Or" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff3c4"/><stop offset=".4" stop-color="{YELLOW}"/>
      <stop offset=".75" stop-color="{GOLD2}"/><stop offset="1" stop-color="{GOLD}"/>
    </linearGradient>
    <linearGradient id="OrPlat" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#a8662d"/><stop offset=".5" stop-color="{YELLOW}"/><stop offset="1" stop-color="{GOLD2}"/>
    </linearGradient>
    <linearGradient id="Sapin" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#2a8a4c"/><stop offset="1" stop-color="{GREEN2}"/>
    </linearGradient>
    <linearGradient id="RougePill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{RED}"/><stop offset="1" stop-color="{NOEL2}"/>
    </linearGradient>
    <linearGradient id="Niche" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{NOEL4}"/><stop offset="1" stop-color="{NOEL2}"/>
    </linearGradient>
  </defs>"""


VECTORISE = True   # True : textes convertis en tracés (rendu identique partout, sans polices installées)
FONTS = HERE.parents[1] / "videos/galzin-baguette/assets/fonts"
_FICHIERS = {(BEBAS, False): "bebas-neue-latin-400-normal.woff2", (CRIMSON, False): "crimson-pro-latin-700-normal.woff2",
             (CRIMSON, True): "crimson-pro-latin-600-italic.woff2", (SCRIPT, False): "dancing-script-latin-700-normal.woff2"}
_cache = {}


def _police(font, italic):
    k = (font, italic)
    if k not in _cache:
        from fontTools.ttLib import TTFont
        f = TTFont(FONTS / _FICHIERS[k])
        _cache[k] = (f, f.getGlyphSet(), f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm)
    return _cache[k]


def _traces(x, y, txt, size, font, anchor, italic, spacing):
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    f, gs, cmap, hmtx, upm = _police(font, italic)
    k = size / upm
    noms = []
    for ch in str(txt):
        g = cmap.get(ord(ch)) or cmap.get(ord(" " if ch == NB else ch))
        if g is None:
            raise SystemExit(f"glyphe manquant {ch!r} dans {font}")
        noms.append(g)
    larg = sum(hmtx[g][0] * k + spacing for g in noms) - spacing
    cur = x - {"middle": larg / 2, "end": larg, "start": 0}[anchor]
    d = []
    for g in noms:
        pen = SVGPathPen(gs, lambda v: f"{v:.1f}")
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, cur, y)))
        d.append(pen.getCommands())
        cur += hmtx[g][0] * k + spacing
    return "".join(d)


def t(x, y, txt, size, fill, font=BEBAS, anchor="middle", italic=False, weight=None, rot=0, spacing=0):
    if VECTORISE:
        tr = f' transform="rotate({rot} {x:.0f} {y:.0f})"' if rot else ""
        return f'<path d="{_traces(x, y, txt, size, font, anchor, italic, spacing)}" fill="{fill}"{tr}/>'
    a = ' font-style="italic"' if italic else ""
    a += f' font-weight="{weight}"' if weight else ""
    a += f' letter-spacing="{spacing}"' if spacing else ""
    a += f' transform="rotate({rot} {x:.0f} {y:.0f})"' if rot else ""
    return (f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" font-family="{font}" '
            f'font-size="{size:.0f}" fill="{fill}"{a}>{escape(str(txt), quote=False)}</text>')


def rogne(pts):
    """Rogne un polygone convexe au format de la page (rien ne dépasse du plan de travail)."""
    for axe, lim, garde in ((0, 0, 1), (0, W, -1), (1, 0, 1), (1, H, -1)):
        out = []
        for a, b in zip(pts, pts[1:] + pts[:1]):
            da, db = (a[axe] - lim) * garde, (b[axe] - lim) * garde
            if da >= 0:
                out.append(a)
            if (da >= 0) != (db >= 0):
                u = da / (da - db)
                out.append((a[0] + u * (b[0] - a[0]), a[1] + u * (b[1] - a[1])))
        pts = out
    return "M" + " L".join(f"{px:.0f} {py:.0f}" for px, py in pts) + "Z" if pts else ""


def titre(x, y, txt, size, fill=CREAM, **k):
    """Titre Bebas Neue avec ombre dure bordeaux décalée (effet « sticker »), sans filtre."""
    return t(x, y + size * .05, txt, size, NOEL4, **k) + t(x, y, txt, size, fill, **k)


def manuscrit(x, y, txt, size, **k):
    return t(x + 3, y + 5, txt, size, NOEL4, SCRIPT, weight=700, **k) + t(x, y, txt, size, YELLOW, SCRIPT, weight=700, **k)


def fond(cy=945):
    o = [f'<g id="FOND"><rect width="{W}" height="{H}" fill="url(#FondNoel)"/>']
    o.append('<g id="RAYONS">')
    for i in range(24):
        a0, a1 = math.radians(i * 15 - 3.75), math.radians(i * 15 + 3.75)
        d = rogne([(740, cy), (740 + 2600 * math.cos(a0), cy + 2600 * math.sin(a0)),
                   (740 + 2600 * math.cos(a1), cy + 2600 * math.sin(a1))])
        if d:
            o.append(f'<path d="{d}" fill="url(#Rayon)"/>')
    o.append('</g></g>')
    return "".join(o)


def neige(seed, eviter=()):
    r = random.Random(seed)
    o = ['<g id="NEIGE">']
    n = 0
    while n < 46:
        x, y, s = r.uniform(30, W - 30), r.uniform(150, H - 200), r.uniform(4, 10)
        if any(x0 - 20 < x < x1 + 20 and y0 - 20 < y < y1 + 20 for x0, y0, x1, y1 in eviter):
            continue
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s:.1f}" fill="#ffffff" opacity="{r.uniform(.35, .85):.2f}"/>')
        n += 1
    return "".join(o) + "</g>"


def sapins(seed, hmax=250, trou=None):
    r = random.Random(seed)
    o = ['<g id="SAPINS">']
    x, i = -60, 0
    while x < W + 40:
        w, h = r.uniform(170, 250), r.uniform(hmax * .5, hmax)
        cx = x + w / 2
        if not (trou and trou[0] < cx < trou[1]):
            o.append(f'<path d="{rogne([(x, H), (cx, H - h), (x + w, H)])}" fill="{GREEN if i % 2 else GREEN2}"/>')
        x += w * .62
        i += 1
    return "".join(o) + "</g>"


def guirlande(n=5, y0=18, creux=95):
    cols = [YELLOW, RED, "#3fae5a", CREAM]
    pas = W / n
    d = f"M0 {y0}"
    amp = []
    for i in range(n):
        xa, xb = i * pas, (i + 1) * pas
        d += f" Q{(xa + xb) / 2:.0f} {y0 + 2 * creux} {xb:.0f} {y0}"
        for k in (1, 2, 3, 4):
            u = k / 5
            px = (1 - u) ** 2 * xa + 2 * u * (1 - u) * (xa + xb) / 2 + u * u * xb
            py = (1 - u) ** 2 * y0 + 2 * u * (1 - u) * (y0 + 2 * creux) + u * u * y0
            amp.append((px, py))
    o = [f'<g id="GUIRLANDE"><path d="{d}" fill="none" stroke="{BROWN2}" stroke-width="7"/>']
    for j, (px, py) in enumerate(amp):
        c = cols[j % 4]
        o.append(f'<circle cx="{px:.0f}" cy="{py + 30:.0f}" r="34" fill="{c}" opacity=".22"/>'
                 f'<rect x="{px - 9:.0f}" y="{py - 4:.0f}" width="18" height="16" fill="{BROWN2}"/>'
                 f'<ellipse cx="{px:.0f}" cy="{py + 32:.0f}" rx="17" ry="24" fill="{c}"/>'
                 f'<ellipse cx="{px - 5:.0f}" cy="{py + 24:.0f}" rx="4" ry="8" fill="#ffffff" opacity=".6"/>')
    return "".join(o) + "</g>"


def pill(cx, cy, w, h, txt, size, style="vert", rot=0):
    fill, stroke, col = {"vert": ("url(#Sapin)", GOLD2, CREAM), "rouge": ("url(#RougePill)", GOLD2, CREAM),
                         "or": ("url(#Or)", NOEL2, NOEL2)}[style]
    g = (f'<rect x="{cx - w / 2:.0f}" y="{cy - h / 2 + 10:.0f}" width="{w}" height="{h}" rx="{h / 2:.0f}" fill="{NOEL4}"/>'
         f'<rect x="{cx - w / 2:.0f}" y="{cy - h / 2:.0f}" width="{w}" height="{h}" rx="{h / 2:.0f}" fill="{fill}" '
         f'stroke="{stroke}" stroke-width="8"/>' + t(cx, cy + size * .36, txt, size, col, spacing=2))
    return f'<g transform="rotate({rot} {cx} {cy})">{g}</g>' if rot else g


def qr(x, y, s):
    """QR officiel (https://linktr.ee/Galzincom) redessiné module par module en carrés vectoriels
    à partir de qr/qr-matrice.txt (matrice relevée sur qr/qr-original.png, donc le même QR)."""
    M = (HERE / "qr" / "qr-matrice.txt").read_text().split()
    n, marge = len(M), 2
    m = s / (n + 2 * marge)
    o = [f'<g id="QR"><rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#ffffff"/><g id="QR_MODULES" fill="#000000">']
    for r, row in enumerate(M):
        c = 0
        while c < n:
            if row[c] == "1":
                c0 = c
                while c < n and row[c] == "1":
                    c += 1
                o.append(f'<rect x="{x + (marge + c0) * m:.2f}" y="{y + (marge + r) * m:.2f}" '
                         f'width="{(c - c0) * m + .3:.2f}" height="{m + .3:.2f}"/>')
            else:
                c += 1
    return "".join(o) + "</g></g>"


def carte(x, y, w, h, rx=30):
    return (f'<rect x="{x + 8}" y="{y + 22}" width="{w}" height="{h}" rx="{rx}" fill="{NOEL4}" opacity=".55"/>'
            f'<rect x="{x - 14}" y="{y - 14}" width="{w + 28}" height="{h + 28}" rx="{rx + 14}" fill="{GREEN}"/>'
            f'<rect x="{x - 6}" y="{y - 6}" width="{w + 12}" height="{h + 12}" rx="{rx + 6}" fill="{GOLD2}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{CREAM}"/>')


def mentions(y, lignes, size=34, x=740, anchor="middle"):
    return "".join(t(x, y + i * size * 1.22, l, size, CREAM, CRIMSON, anchor=anchor, italic=True, weight=600)
                   for i, l in enumerate(lignes))


MENTIONS = ["La Roue : 1 partie par jour avec votre carte de fidélité Galzin, jusqu'au 24 décembre,",
            "dans la limite des stocks, selon l'assortiment de la boutique. Bûches : tirages au sort",
            "les jeudis 3, 10 et 17 décembre. Règlements des jeux via le QR code."]


def svg(body, title):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" '
            f'xmlns:xlink="http://www.w3.org/1999/xlink" width="{W / 10}mm" height="{H / 10}mm" '
            f'viewBox="0 0 {W} {H}">\n  <title>{title}</title>{DEFS}\n{body}\n</svg>\n')


# --- Proposition 1 : le QR au cœur de la roue --------------------------------------------
def prop1():
    cx, cy, R = 740, 1475, 465
    cols = [NOEL, CREAM, GREEN, GOLD2]
    roue = [f'<g id="ROUE"><circle cx="{cx}" cy="{cy + 22}" r="{R + 34}" fill="{NOEL4}" opacity=".6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R + 34}" fill="url(#OrPlat)" stroke="{BROWN2}" stroke-width="8"/>']
    for i in range(10):
        a0, a1 = math.radians(i * 36 - 90), math.radians(i * 36 - 54)
        roue.append(f'<path d="M{cx} {cy} L{cx + R * math.cos(a0):.1f} {cy + R * math.sin(a0):.1f} '
                    f'A{R} {R} 0 0 1 {cx + R * math.cos(a1):.1f} {cy + R * math.sin(a1):.1f}Z" '
                    f'fill="{cols[i % 4]}" stroke="{BROWN2}" stroke-width="5"/>')
    for i in range(20):
        a = math.radians(i * 18 - 90)
        roue.append(f'<circle cx="{cx + (R + 17) * math.cos(a):.1f}" cy="{cy + (R + 17) * math.sin(a):.1f}" r="9" '
                    f'fill="{CREAM if i % 2 else NOEL}"/>')
    roue.append(f'<path d="M{cx - 62} {cy - R - 78} L{cx + 62} {cy - R - 78} L{cx} {cy - R + 48}Z" fill="url(#Or)" '
                f'stroke="{BROWN2}" stroke-width="8" stroke-linejoin="round"/>'
                f'<circle cx="{cx}" cy="{cy - R - 62}" r="20" fill="{NOEL}" stroke="{BROWN2}" stroke-width="6"/></g>')
    s = 540
    body = [fond(cy), neige(11, [(cx - R - 40, cy - R - 40, cx + R + 40, cy + R + 40)]), guirlande(),
            sapins(3, 210), "".join(roue),
            '<g id="CARTE_QR">', carte(cx - s / 2 - 30, cy - s / 2 - 30, s + 60, s + 60), qr(cx - s / 2, cy - s / 2, s), '</g>',
            '<g id="TEXTES">',
            manuscrit(740, 300, "Maison Galzin vous offre", 96),
            titre(740, 560, "2 JEUX DE NOËL", 250, "url(#Or)", spacing=4),
            pill(740, 690, 1300, 118, f"LA ROUE{NB}: 100{NB}% GAGNANT, JUSQU'À -30{NB}%", 80, "vert"),
            pill(740, 835, 1300, 118, f"+ 3 BÛCHES À GAGNER CHAQUE SEMAINE", 80, "or"),
            '</g>',
            '<g id="LOGO_MENTIONS">', logo(40, 1850, 210),
            f'<rect x="270" y="1968" width="1210" height="132" fill="{NOEL4}" opacity=".8"/>',
            mentions(2006, MENTIONS, 30, 290, "start"), '</g>']
    return svg("\n".join(body), "Galzin — Roue de Noël A5 — proposition 1 (la roue)")


# --- Proposition 2 : la porte du calendrier de l'Avent (composition du visuel d'origine) ---
def prop2():
    nx, ny, s = 430, 1010, 620          # QR
    x0, y0, x1, y1 = nx - 70, ny - 70, nx + s + 70, ny + s + 70   # niche
    porte = (f'<g id="PORTE"><rect x="{x0 - 22}" y="{y0 - 22}" width="{x1 - x0 + 44}" height="{y1 - y0 + 44}" fill="{GOLD2}"/>'
             f'<rect x="{x0 - 12}" y="{y0 - 12}" width="{x1 - x0 + 24}" height="{y1 - y0 + 24}" fill="{GREEN2}"/>'
             f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="url(#Niche)"/>'
             f'<path d="M{x0} {y0} L{x1} {y0} L{x1} {y0 + 60} L{x0 + 60} {y0 + 60} L{x0 + 60} {y1} L{x0} {y1}Z" '
             f'fill="{NOEL4}" opacity=".55"/>'
             # battant ouvert vers la gauche, en perspective
             f'<path d="M{x0 - 12} {y0 - 12} L70 {y0 - 150} L70 {y1 + 150} L{x0 - 12} {y1 + 12}Z" fill="url(#Sapin)" '
             f'stroke="{GOLD2}" stroke-width="10" stroke-linejoin="round"/>'
             f'<path d="M{x0 - 52} {y0 + 40} L112 {y0 - 80} L112 {y1 + 80} L{x0 - 52} {y1 - 40}Z" fill="none" '
             f'stroke="{GOLD2}" stroke-width="5" opacity=".7"/>'
             f'<circle cx="118" cy="{(y0 + y1) / 2:.0f}" r="20" fill="url(#Or)" stroke="{BROWN2}" stroke-width="5"/>'
             + t(212, (y0 + y1) / 2 + 95, "1", 300, "url(#Or)") + '</g>')
    body = [fond(1320), neige(5, [(x0 - 30, y0 - 30, x1 + 30, y1 + 30)]), guirlande(), sapins(8, 200, (560, 920)), porte,
            '<g id="CARTE_QR">', carte(nx - 28, ny - 28, s + 56, s + 56, 26), qr(nx, ny, s), '</g>',
            '<g id="TEXTES">',
            manuscrit(740, 330, "Le calendrier", 150),
            titre(740, 640, "DE L'AVENT", 370, "url(#Or)", spacing=4),
            t(740, 745, "Scannez et jouez à nos 2 jeux de Noël :", 66, CREAM, CRIMSON, italic=True, weight=600),
            t(740, 825, f"des cadeaux à gagner chaque jour{NB}!", 66, CREAM, CRIMSON, italic=True, weight=600),
            '</g>',
            '<g id="PASTILLES">', pill(1085, 940, 660, 118, f"LA ROUE{NB}: JUSQU'À -30{NB}%", 78, "vert", rot=4),
            pill(1150, 1800, 600, 125, "3 BÛCHES À GAGNER", 88, "or", rot=-5), '</g>',
            '<g id="LOGO_MENTIONS">', logo(650, 1770, 180),
            f'<rect x="0" y="1968" width="{W}" height="132" fill="{NOEL4}" opacity=".8"/>',
            mentions(2006, MENTIONS, 30), '</g>']
    return svg("\n".join(body), "Galzin — Roue de Noël A5 — proposition 2 (porte de l'Avent)")


# --- Proposition 3 : 1 · 2 · 3, le mode d'emploi en trois mots --------------------------------
def prop3():
    def badge(cx, cy, n):
        return (f'<circle cx="{cx}" cy="{cy + 10}" r="82" fill="{NOEL4}"/>'
                f'<circle cx="{cx}" cy="{cy}" r="82" fill="url(#Or)" stroke="{NOEL3}" stroke-width="12"/>'
                + t(cx, cy + 50, n, 140, NOEL2))
    s = 560
    kx, ky, kw, kh = 770, 1165, 640, 780    # ticket
    ticket = (carte(kx, ky, kw, kh)
              + t(kx + kw / 2, ky + 95, "SCANNEZ-MOI", 104, NOEL2, spacing=3)
              + f'<line x1="{kx + 40}" y1="{ky + 128}" x2="{kx + kw - 40}" y2="{ky + 128}" stroke="{NOEL}" '
                f'stroke-width="5" stroke-dasharray="16 12"/>'
              + f'<circle cx="{kx}" cy="{ky + 128}" r="20" fill="{NOEL2}"/><circle cx="{kx + kw}" cy="{ky + 128}" r="20" fill="{NOEL2}"/>'
              + qr(kx + (kw - s) / 2, ky + 180, s))
    body = [fond(900), neige(21, [(kx - 30, ky - 30, kx + kw + 30, ky + kh + 30)]), guirlande(), sapins(14, 230),
            '<g id="TEXTES">',
            manuscrit(640, 310, "Les jeux de Noël Galzin", 104),
            badge(150, 478, "1"), titre(260, 560, "SCANNEZ", 250, anchor="start", spacing=3),
            badge(150, 718, "2"), titre(260, 800, "JOUEZ", 250, anchor="start", spacing=3),
            badge(150, 958, "3"), titre(260, 1040, "GAGNEZ !", 250, "url(#Or)", anchor="start", spacing=3),
            '</g>',
            '<g id="PASTILLES">', pill(385, 1265, 650, 128, "LA ROUE DE NOËL", 96, "vert", rot=-3),
            t(385, 1400, f"100{NB}% gagnant,", 66, CREAM, CRIMSON, italic=True, weight=600),
            t(385, 1472, f"jusqu'à -30{NB}%{NB}!", 66, CREAM, CRIMSON, italic=True, weight=600),
            pill(385, 1640, 650, 128, "3 BÛCHES À GAGNER", 96, "or", rot=3),
            t(385, 1775, "par tirage au sort,", 66, CREAM, CRIMSON, italic=True, weight=600),
            t(385, 1847, "chaque semaine", 66, CREAM, CRIMSON, italic=True, weight=600),
            '</g>',
            '<g id="TICKET_QR">', ticket, '</g>',
            '<g id="LOGO_MENTIONS">', logo(1250, 175, 185),
            f'<rect x="0" y="1968" width="{W}" height="132" fill="{NOEL4}" opacity=".8"/>',
            mentions(2006, MENTIONS, 30), '</g>']
    return svg("\n".join(body), "Galzin — Roue de Noël A5 — proposition 3 (scannez, tournez, gagnez)")


if __name__ == "__main__":
    for VECTORISE, suffixe in ((True, ""), (False, "-textes-modifiables")):
        for i, f in enumerate((prop1, prop2, prop3), 1):
            p = HERE / f"galzin-roue-noel-A5-prop{i}{suffixe}.svg"
            p.write_text(f(), encoding="utf-8")
            print(p.name, f"{p.stat().st_size / 1024:.0f} Ko")

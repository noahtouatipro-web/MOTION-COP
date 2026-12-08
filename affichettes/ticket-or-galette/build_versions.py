"""Ticket d'or Galzin — planche de versions (recto seul) pour choisir une direction.

Usage : python3 build_versions.py  ->  galzin-ticket-or-versions.svg
Chaque version est un groupe nommé (VERSION_A … VERSION_E). Unités : 1 unité = 0,1 mm.
La version retenue sera déclinée en recto-verso dans build.py.
"""
import math
from pathlib import Path

import build as A
from build import C, IMPACT, HEROICA, couronne, text
from galzin_kit import ASSETS, image, ovale_prix, svg, tirets

HERE = Path(__file__).parent

OR = (f'<defs><linearGradient id="Or" x1="0" y1="0" x2="1" y2="1">'
      f'<stop offset="0" stop-color="{C["cuivre"]}"/><stop offset="0.22" stop-color="#D89D58"/>'
      f'<stop offset="0.45" stop-color="{C["cuivre_clair"]}"/><stop offset="0.6" stop-color="#FBE3B0"/>'
      f'<stop offset="0.78" stop-color="#D89D58"/><stop offset="1" stop-color="{C["cuivre"]}"/>'
      f'</linearGradient></defs>')


def etoile(cx, cy, r, fill):
    return (f'<path fill="{fill}" d="M{cx} {cy - r}Q{cx + r * .12:.0f} {cy - r * .12:.0f} {cx + r} {cy}'
            f'Q{cx + r * .12:.0f} {cy + r * .12:.0f} {cx} {cy + r}Q{cx - r * .12:.0f} {cy + r * .12:.0f} {cx - r} {cy}'
            f'Q{cx - r * .12:.0f} {cy - r * .12:.0f} {cx} {cy - r}Z"/>')
FONCE, CHOCO, CREME, CLAIR = C["chocolat_fonce"], C["chocolat"], C["creme"], C["cuivre_clair"]
NUM, SEM = "01", "SEMAINE 1"


def logo(x, y, s, vid):
    return image(ASSETS / "galzin-logo-hd.png", x, y, s, s, 500, id=f"galzin-logo-{vid}")


def titre(x, y, t):
    return text(x, y - 30, t, 50, "#7A7A7A", anchor="start")


def pilule(cx, cy, w, h, t, fond, encre, size):
    return (f'<rect x="{cx - w / 2:.0f}" y="{cy - h / 2:.0f}" width="{w}" height="{h}" rx="{h / 2:.0f}" fill="{fond}"/>'
            + text(cx, cy + size * 0.36, t, size, encre, spacing=3))


# ── B — Chocolat & or : ticket de cinéma à bords dentelés
def version_b(x, y, w=1500, h=700):
    n, r = 8, 26
    pas = h / n
    d = f"M{x} {y}H{x + w}"
    for i in range(n):
        cy = y + pas * (i + 0.5)
        d += f"V{cy - r:.0f}A{r} {r} 0 0 0 {x + w} {cy + r:.0f}"
    d += f"V{y + h}H{x}"
    for i in reversed(range(n)):
        cy = y + pas * (i + 0.5)
        d += f"V{cy + r:.0f}A{r} {r} 0 0 0 {x} {cy - r:.0f}"
    d += "Z"
    cx = x + w / 2
    return ('<g id="VERSION_B">'
            f'<path d="{d}" fill="{CHOCO}"/>'
            f'<rect x="{x + 62}" y="{y + 36}" width="{w - 124}" height="{h - 72}" rx="26" fill="none" stroke="url(#Or)" stroke-width="7"/>'
            f'<rect x="{x + 80}" y="{y + 54}" width="{w - 160}" height="{h - 108}" rx="16" fill="none" stroke="{C["caramel"]}" stroke-width="2.5"/>'
            + logo(x + 115, y + 85, 190, "b")
            + text(x + 340, y + 165, "GALETTE DES ROIS 2027", 62, CREME, anchor="start", spacing=6)
            + text(x + 340, y + 232, "10 gagnants par semaine", 50, CLAIR, HEROICA, "start", italic=True, bold=True)
            + ovale_prix(x + 1245, y + 170, 150, 78, f"N°{NUM}", "cuivre", 84, -6)
            + text(cx, y + 500, "TICKET D'OR", 262, "url(#Or)")
            + text(cx - 60, y + 612, "Vous avez gagné !", 62, CREME, HEROICA, italic=True, bold=True)
            + tirets(cx - 355, y + 592, "g", CLAIR, 0.55) + tirets(cx + 235, y + 592, "d", CLAIR, 0.55)
            + pilule(x + 1265, y + 592, 250, 74, SEM, "url(#Or)", FONCE, 46)
            + etoile(x + 150, y + 600, 26, CLAIR)
            + '</g>')


# ── C — Vagues Galzin : la charte des affiches (vagues, ovale cuivré, pastille orange-rouge)
def version_c(x, y, w=1500, h=700):
    r = 50
    haut = (f"M{x + r} {y}H{x + w - r}A{r} {r} 0 0 1 {x + w} {y + r}V{y + 215}"
            f"C{x + 1150} {y + 310} {x + 800} {y + 180} {x + 450} {y + 250}C{x + 300} {y + 280} {x + 130} {y + 285} {x} {y + 262}"
            f"V{y + r}A{r} {r} 0 0 1 {x + r} {y}Z")
    lis1 = (f"M{x} {y + 292}C{x + 130} {y + 315} {x + 300} {y + 310} {x + 450} {y + 280}"
            f"C{x + 800} {y + 210} {x + 1150} {y + 340} {x + w} {y + 245}")
    bas = (f"M{x} {y + 612}C{x + 500} {y + 560} {x + 1000} {y + 652} {x + w} {y + 590}V{y + h - r}"
           f"A{r} {r} 0 0 1 {x + w - r} {y + h}H{x + r}A{r} {r} 0 0 1 {x} {y + h - r}Z")
    lis2 = f"M{x} {y + 588}C{x + 500} {y + 536} {x + 1000} {y + 628} {x + w} {y + 566}"
    cx = x + w / 2
    return ('<g id="VERSION_C">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{CREME}"/>'
            f'<path d="{haut}" fill="{CHOCO}"/><path d="{bas}" fill="{CHOCO}"/>'
            f'<path d="{lis1}" fill="none" stroke="{C["caramel"]}" stroke-width="7"/>'
            f'<path d="{lis2}" fill="none" stroke="{C["caramel"]}" stroke-width="7"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{FONCE}" stroke-width="8"/>'
            + logo(x + 55, y + 35, 215, "c")
            + text(x + 850, y + 160, "VOUS AVEZ GAGNÉ !", 128, CREME)
            + ovale_prix(cx - 20, y + 440, 540, 132, "Ticket d'or", "cuivre", 172, -3)
            + f'<g transform="rotate(8 {x + 1335} {y + 330})"><circle cx="{x + 1335}" cy="{y + 330}" r="92" '
              f'fill="url(#OrangeRouge)" stroke="{CREME}" stroke-width="10"/>'
            + text(x + 1335, y + 353, f"N°{NUM}", 70, C["blanc"]) + '</g>'
            + text(x + 70, y + 668, "GALETTE DES ROIS 2027", 48, CREME, anchor="start", spacing=4)
            + text(x + w - 70, y + 668, f"{SEM} · 10 TICKETS PAR SEMAINE", 48, CLAIR, anchor="end", spacing=3)
            + '</g>')


# ── D — Médaille : vertical, la médaille d'or du Championnat des Rois
def version_d(x, y, w=700, h=1500):
    r, p, yp = 50, 24, y + 1200
    d = (f"M{x + r} {y}H{x + w - r}A{r} {r} 0 0 1 {x + w} {y + r}V{yp - p}A{p} {p} 0 0 0 {x + w} {yp + p}"
         f"V{y + h - r}A{r} {r} 0 0 1 {x + w - r} {y + h}H{x + r}A{r} {r} 0 0 1 {x} {y + h - r}"
         f"V{yp + p}A{p} {p} 0 0 0 {x} {yp - p}V{y + r}A{r} {r} 0 0 1 {x + r} {y}Z")
    cx, cy = x + w / 2, y + 760
    pts = []
    for i in range(56):
        a = math.pi * i / 28
        rad = 272 if i % 2 == 0 else 250
        pts.append(f"{cx + rad * math.cos(a):.0f} {cy + rad * math.sin(a):.0f}")
    ruban = (f'<path fill="url(#OrangeRouge)" d="M{cx - 205} {y + 285}H{cx - 95}L{cx + 30} {y + 590}H{cx - 80}Z"/>'
             f'<path fill="{C["rouge"]}" d="M{cx + 205} {y + 285}H{cx + 95}L{cx - 30} {y + 590}H{cx + 80}Z"/>')
    return ('<g id="VERSION_D">'
            f'<path d="{d}" fill="{CHOCO}" stroke="{FONCE}" stroke-width="8"/>'
            f'<path d="M{x + 40} {yp}H{x + w - 40}" fill="none" stroke="{CLAIR}" stroke-width="5" stroke-dasharray="16 14"/>'
            + logo(cx - 105, y + 50, 210, "d") + ruban
            + f'<path fill="url(#Or)" d="M{"L".join(pts)}Z"/>'
            f'<circle cx="{cx}" cy="{cy}" r="212" fill="none" stroke="{FONCE}" stroke-width="6"/>'
            + couronne(cx, cy - 162, 80, FONCE)
            + text(cx, cy - 22, "TICKET", 112, FONCE) + text(cx, cy + 132, "D'OR", 166, FONCE)
            + text(cx, y + 1095, "GALETTE DES ROIS", 76, CREME, spacing=3)
            + text(cx, y + 1160, "Édition 2027", 56, CLAIR, HEROICA, italic=True, bold=True)
            + text(cx, y + 1345, f"N° {NUM} / 10", 112, "url(#Or)")
            + pilule(cx, y + 1415, 290, 76, SEM, CREME, CHOCO, 48)
            + '</g>')


# ── E — Carte dorée : format carte de visite 85 × 55 mm, rayons et bandeau orange-rouge
def version_e(x, y, w=850, h=550):
    cx, cy = x + w / 2, y + 265

    def bord(a):
        dx, dy = math.cos(a), math.sin(a)
        t = min((w / 2 + (cx - x - w / 2) * (1 if dx < 0 else -1)) / abs(dx) if dx else 9e9,
                ((y + h - cy) if dy > 0 else (cy - y)) / abs(dy) if dy else 9e9)
        return cx + dx * t, cy + dy * t

    rayons, n = "", 28
    for i in range(0, n, 2):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        (x0, y0), (x1, y1) = bord(a0), bord(a1)
        coin = ""
        e0 = abs(x0 - x) < 1 or abs(x0 - x - w) < 1          # sur un bord vertical ?
        e1 = abs(x1 - x) < 1 or abs(x1 - x - w) < 1
        if e0 != e1:
            kx, ky = (x0, y1) if e0 else (x1, y0)
            coin = f"L{kx:.0f} {ky:.0f}"
        rayons += f'<path d="M{cx:.0f} {cy:.0f}L{x0:.0f} {y0:.0f}{coin}L{x1:.0f} {y1:.0f}Z"/>'
    return ('<g id="VERSION_E">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#Or)"/>'
            f'<g fill="{CREME}" fill-opacity="0.28">{rayons}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{FONCE}" stroke-width="8"/>'
            f'<rect x="{x + 24}" y="{y + 24}" width="{w - 48}" height="{h - 48}" fill="none" stroke="{CHOCO}" stroke-width="3"/>'
            + couronne(cx, y + 110, 130, FONCE)
            + f'<g transform="rotate(-3 {cx} {cy})"><rect x="{x + 55}" y="{cy - 82}" width="{w - 110}" height="164" rx="34" '
              f'fill="url(#OrangeRouge)" stroke="{CREME}" stroke-width="8"/></g>'
            + text(cx, cy + 55, "TICKET D'OR", 152, C["blanc"], rot=-3)
            + text(cx, y + 408, "Galette des rois 2027", 50, FONCE, HEROICA, italic=True, bold=True)
            + logo(x + 45, y + 400, 115, "e")
            + text(x + w - 50, y + 468, SEM, 36, CHOCO, anchor="end", spacing=3)
            + text(x + w - 50, y + 516, f"N° {NUM} / 10", 52, FONCE, anchor="end")
            + '</g>')


def planche():
    xa, xb, xd, y1, y2 = 100, 1750, 3400, 180, 1080
    W, H = xd + 700 + 100, y2 + 700 + 100
    b = [OR, f'<g id="FOND_PLANCHE"><rect width="{W}" height="{H}" fill="#F4F1EC"/></g>', '<g id="LEGENDES">'
         + titre(xa, y1, "A — Classique doré · 150 × 70 mm (déjà vue)") + titre(xb, y1, "B — Chocolat & or · 150 × 70 mm")
         + titre(xa, y2, "C — Vagues Galzin · 150 × 70 mm") + titre(xb, y2, "E — Carte dorée · 85 × 55 mm")
         + titre(xd, y1, "D — Médaille · 70 × 150 mm") + '</g>',
         f'<g id="VERSION_A" transform="translate({xa - A.X0} {y1 - A.Y0})">{A.recto()}</g>',
         version_b(xb, y1), version_c(xa, y2), version_e(xb, y2), version_d(xd, y1)]
    return svg(W, H, "\n".join(b), "Galzin - Ticket d'or : versions")


if __name__ == "__main__":
    s = planche()
    out = HERE / "galzin-ticket-or-versions.svg"
    out.write_text(s, encoding="utf-8")
    print(f"{out.name} : {len(s) / 1e6:.1f} Mo")

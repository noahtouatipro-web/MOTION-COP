"""Ticket d'or Galzin — galette des rois 2027 (recto-verso, 150 x 70 mm, charte Galzin).

Usage : python3 build.py  ->  galzin-ticket-or-recto-verso.svg (à ouvrir dans Illustrator).
Unités : 1 unité = 0,1 mm. Les deux faces sont côte à côte (groupes RECTO / VERSO).
Le talon (à droite au recto, donc à gauche au verso) se détache en boutique.

Première maquette : le lot, la date limite et le règlement restent à définir (voir CONTENU).
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, HEROICA, svg, text, logo  # noqa: E402

TW, TH = 1500, 700          # le ticket
TALON = 370                 # largeur du talon détachable
W, H = 2 * TW + 400, TH + 240
X0, Y0 = 100, 140
X1 = X0 + TW + 200

# ── CONTENU — à modifier ici
NUMERO, TOTAL, SEMAINE = "01", "10", "SEMAINE 1"
LOT = ""                    # ex. « UNE GALETTE 6 PARTS OFFERTE » ; vide = à compléter
ANNEE = "2027"

OR = (f'<defs><linearGradient id="Or" x1="0" y1="0" x2="1" y2="1">'
      f'<stop offset="0" stop-color="{C["cuivre"]}"/><stop offset="0.22" stop-color="#D89D58"/>'
      f'<stop offset="0.45" stop-color="{C["cuivre_clair"]}"/><stop offset="0.6" stop-color="#FBE3B0"/>'
      f'<stop offset="0.78" stop-color="#D89D58"/><stop offset="1" stop-color="{C["cuivre"]}"/>'
      f'</linearGradient></defs>')


def contour(x, y, xp, inset=0):
    """Ticket : coins arrondis, encoches sur les côtés et sur la ligne de talon (xp)."""
    r, n, p = 40 - inset * 0.4, 46 + inset, 22 + inset
    l, t, rt, b, ym = x + inset, y + inset, x + TW - inset, y + TH - inset, y + TH / 2
    return (f'M{l + r} {t}H{xp - p}A{p} {p} 0 0 0 {xp + p} {t}H{rt - r}A{r} {r} 0 0 1 {rt} {t + r}'
            f'V{ym - n}A{n} {n} 0 0 0 {rt} {ym + n}V{b - r}A{r} {r} 0 0 1 {rt - r} {b}'
            f'H{xp + p}A{p} {p} 0 0 0 {xp - p} {b}H{l + r}A{r} {r} 0 0 1 {l} {b - r}'
            f'V{ym + n}A{n} {n} 0 0 0 {l} {ym - n}V{t + r}A{r} {r} 0 0 1 {l + r} {t}Z')


def couronne(cx, cy, w, fill):
    """Couronne des rois : cinq pointes, perles, bandeau."""
    k = w / 100
    pts = [(-50, 22), (-50, -18), (-27, 4), (0, -34), (27, 4), (50, -18), (50, 22)]
    d = "M" + "L".join(f"{cx + a * k:.0f} {cy + b * k:.0f}" for a, b in pts) + "Z"
    perles = ''.join(f'<circle cx="{cx + a * k:.0f}" cy="{cy + b * k:.0f}" r="{6 * k:.0f}"/>'
                     for a, b in ((-50, -24), (0, -41), (50, -24)))
    return (f'<g fill="{fill}"><path d="{d}"/>{perles}'
            f'<rect x="{cx - 50 * k:.0f}" y="{cy + 28 * k:.0f}" width="{w:.0f}" height="{11 * k:.0f}" rx="{4 * k:.0f}"/></g>')


def etoile(cx, cy, r, fill):
    return (f'<path fill="{fill}" d="M{cx} {cy - r}Q{cx + r * .12:.0f} {cy - r * .12:.0f} {cx + r} {cy}'
            f'Q{cx + r * .12:.0f} {cy + r * .12:.0f} {cx} {cy + r}Q{cx - r * .12:.0f} {cy + r * .12:.0f} {cx - r} {cy}'
            f'Q{cx - r * .12:.0f} {cy - r * .12:.0f} {cx} {cy - r}Z"/>')


def perfo(xp, y):
    return (f'<path fill="none" stroke="{C["chocolat_fonce"]}" stroke-width="5" stroke-dasharray="16 14" '
            f'd="M{xp} {y + 44}V{y + TH - 44}"/>')


def recto():
    x, y, xp = X0, Y0, X0 + TW - TALON
    cm, ct = x + (TW - TALON) / 2, xp + TALON / 2 - 10      # centres du corps et du talon
    f = C["chocolat_fonce"]
    L = [f'<g id="RECTO_FOND"><path d="{contour(x, y, xp)}" fill="url(#Or)" stroke="{f}" stroke-width="8"/>'
         f'<path d="{contour(x, y, xp, 26)}" fill="none" stroke="{C["chocolat"]}" stroke-width="4"/>'
         + perfo(xp, y) + '</g>']
    L.append('<g id="RECTO_DECOR">'
             + etoile(x + 125, y + 620, 32, C["creme"]) + etoile(xp - 115, y + 620, 32, C["creme"])
             + etoile(xp - 305, y + 80, 22, C["creme"]) + etoile(xp - 70, y + 215, 22, C["creme"])
             + couronne(xp - 190, y + 150, 170, f) + '</g>')
    L.append('<g id="RECTO_TEXTES">'
             + text(x + 300, y + 135, "GALETTE DES ROIS", 62, f, anchor="start", spacing=5)
             + text(x + 300, y + 205, f"Édition {ANNEE}", 52, C["chocolat"], HEROICA, "start", italic=True, bold=True)
             + text(cm + 5, y + 465, "TICKET D'OR", 236, C["cuivre_clair"])
             + text(cm, y + 460, "TICKET D'OR", 236, f)
             + text(cm, y + 565, "Vous faites partie des 10 gagnants de la semaine !", 46, f, HEROICA,
                    italic=True, bold=True)
             + '</g>')
    L.append('<g id="RECTO_TALON">'
             + couronne(ct, y + 120, 110, f)
             + text(ct, y + 245, "N°", 60, f)
             + text(ct, y + 430, NUMERO, 200, f)
             + text(ct, y + 500, f"SUR {TOTAL}", 54, f, spacing=4)
             + f'<rect x="{ct - 140:.0f}" y="{y + 540}" width="280" height="80" rx="40" fill="{C["chocolat"]}"/>'
             + text(ct, y + 598, SEMAINE, 50, C["creme"], spacing=3)
             + '</g>')
    L.append('<g id="RECTO_LOGO">' + logo(x + 85, y + 62, 190) + '</g>')
    return '<g id="RECTO">' + ''.join(L) + '</g>'


def verso():
    x, y, xp = X1, Y0, X1 + TALON
    cm, ct = xp + (TW - TALON) / 2, x + TALON / 2 + 10
    f = C["chocolat"]
    L = [f'<g id="VERSO_FOND"><path d="{contour(x, y, xp)}" fill="{C["creme"]}" stroke="{C["chocolat_fonce"]}" stroke-width="8"/>'
         f'<path d="{contour(x, y, xp, 26)}" fill="none" stroke="url(#Or)" stroke-width="8"/>'
         + perfo(xp, y) + '</g>']
    lot = LOT or "VOTRE LOT :"
    L.append('<g id="VERSO_TEXTES">'
             + text(cm, y + 205, "FÉLICITATIONS !", 150, f)
             + text(cm, y + 285, "Vous avez trouvé l'un des 10 tickets d'or", 50, f, HEROICA, bold=True)
             + text(cm, y + 345, "mis en jeu cette semaine chez Galzin.", 50, f, HEROICA, bold=True)
             + f'<rect x="{xp + 80}" y="{y + 385}" width="{TW - TALON - 170}" height="120" rx="40" fill="url(#OrangeRouge)"/>'
             + (text(cm, y + 470, lot, 76, C["blanc"]) if LOT else text(xp + 125, y + 470, lot, 76, C["blanc"], anchor="start"))
             + text(cm, y + 572, f"À présenter en boutique avant le  ....... / ....... / {ANNEE}", 40, f, HEROICA, bold=True)
             + text(cm, y + 632, "Ticket non échangeable, non remboursable. Règlement du jeu disponible en boutique.",
                    25, f, HEROICA, italic=True)
             + '</g>')
    L.append('<g id="VERSO_TALON">'
             + text(ct, y + 135, "RÉSERVÉ BOUTIQUE", 38, f, spacing=2)
             + f'<rect x="{ct - 125:.0f}" y="{y + 175}" width="250" height="250" rx="24" fill="none" stroke="{C["caramel"]}" '
               f'stroke-width="5" stroke-dasharray="18 12"/>'
             + text(ct, y + 312, "cachet", 40, C["caramel"], HEROICA, italic=True)
             + text(ct, y + 500, "Remis le", 38, f, HEROICA, bold=True)
             + text(ct, y + 565, "..... / ..... / .....", 38, f, HEROICA, bold=True)
             + '</g>')
    return '<g id="VERSO">' + ''.join(L) + '</g>'


def ticket():
    rep = ('<g id="REPERES">' + text(X0, 95, "RECTO — 150 × 70 mm", 44, "#8A8A8A", anchor="start")
           + text(X1, 95, "VERSO", 44, "#8A8A8A", anchor="start") + '</g>')
    return svg(W, H, OR + rep + recto() + verso(), "Galzin - Ticket d'or galette des rois (recto-verso)")


if __name__ == "__main__":
    s = ticket()
    out = HERE / "galzin-ticket-or-recto-verso.svg"
    out.write_text(s, encoding="utf-8")
    print(f"{out.name} : {len(s) / 1e6:.1f} Mo")

"""Ticket d'or Galzin — galette des rois 2027 (recto-verso, 150 x 70 mm, charte Galzin).

Usage : python3 build.py  ->  galzin-ticket-or-recto-verso.svg (à ouvrir dans Illustrator).
Unités : 1 unité = 0,1 mm. Les deux faces sont côte à côte (groupes RECTO / VERSO).

Le talon (à droite au recto, donc à gauche au verso) porte le code-barres promo : la boutique
le scanne, le détache et le garde ; le client repart avec le ticket.

SVG volontairement simple pour Illustrator : identifiants uniques, calques nommés, pas de
dégradé sur le texte, pas d'interlettrage, de masque, de filtre ni de paint-order.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import ASSETS, C, IMPACT, HEROICA, svg, text, image, ovale_prix, tirets  # noqa: E402

TW, TH = 1500, 700          # le ticket
TALON = 370                 # largeur du talon détachable
W, H = 2 * TW + 400, TH + 240
X0, Y0 = 100, 140
X1 = X0 + TW + 200
R, N, P = 40, 46, 22        # rayons : coins, encoches latérales, encoches du talon

# ── CONTENU — à modifier ici
NUMERO, TOTAL, SEMAINE = "01", "10", "SEMAINE 1"
LOT_RECTO = "Une galette des rois offerte"
LOT_VERSO = "1 GALETTE DES ROIS OFFERTE"
ANNEE = "2027"

FONCE, CHOCO, CREME, CLAIR = C["chocolat_fonce"], C["chocolat"], C["creme"], C["cuivre_clair"]


def contour(x, y, xp):
    """Ticket entier : coins arrondis, encoches sur les côtés et sur la ligne de talon (xp)."""
    l, t, rt, b, ym = x, y, x + TW, y + TH, y + TH / 2
    return (f'M{l + R} {t}H{xp - P}A{P} {P} 0 0 0 {xp + P} {t}H{rt - R}A{R} {R} 0 0 1 {rt} {t + R}'
            f'V{ym - N}A{N} {N} 0 0 0 {rt} {ym + N}V{b - R}A{R} {R} 0 0 1 {rt - R} {b}'
            f'H{xp + P}A{P} {P} 0 0 0 {xp - P} {b}H{l + R}A{R} {R} 0 0 1 {l} {b - R}'
            f'V{ym + N}A{N} {N} 0 0 0 {l} {ym - N}V{t + R}A{R} {R} 0 0 1 {l + R} {t}Z')


def corps(x, y, xp):
    """Partie du ticket à gauche de la ligne de talon (le corps doré du recto)."""
    l, t, b, ym = x, y, y + TH, y + TH / 2
    return (f'M{l + R} {t}H{xp - P}A{P} {P} 0 0 0 {xp} {t + P}V{b - P}A{P} {P} 0 0 0 {xp - P} {b}'
            f'H{l + R}A{R} {R} 0 0 1 {l} {b - R}V{ym + N}A{N} {N} 0 0 0 {l} {ym - N}V{t + R}A{R} {R} 0 0 1 {l + R} {t}Z')


def vague(x, y, xp, miroir=False):
    """Bandeau chocolat ondulé en haut du ticket + son liseré caramel (signature Galzin)."""
    pts = [(1500, 175), (1150, 270), (800, 140), (450, 210), (300, 240), (130, 245), (0, 222)]
    if miroir:
        pts = [(TW - px, py) for px, py in reversed(pts)]

    def courbe(dy):
        q = [(x + px, y + py + dy) for px, py in pts]
        return (f'C{q[1][0]} {q[1][1]} {q[2][0]} {q[2][1]} {q[3][0]} {q[3][1]}'
                f'C{q[4][0]} {q[4][1]} {q[5][0]} {q[5][1]} {q[6][0]} {q[6][1]}')

    l, t, rt = x, y, x + TW
    bande = (f'M{l} {y + pts[6][1]}V{t + R}A{R} {R} 0 0 1 {l + R} {t}H{xp - P}A{P} {P} 0 0 0 {xp + P} {t}'
             f'H{rt - R}A{R} {R} 0 0 1 {rt} {t + R}V{y + pts[0][1]}{courbe(0)}Z')
    lisere = f'M{rt} {y + pts[0][1] + 26}{courbe(26)}'
    return (f'<path d="{bande}" fill="{CHOCO}"/>'
            f'<path d="{lisere}" fill="none" stroke="{C["caramel"]}" stroke-width="7"/>')


def couronne(cx, cy, w, fill):
    """Couronne des rois : cinq pointes, perles, bandeau."""
    k = w / 100
    pts = [(-50, 22), (-50, -18), (-27, 4), (0, -34), (27, 4), (50, -18), (50, 22)]
    d = "M" + "L".join(f"{cx + a * k:.0f} {cy + b * k:.0f}" for a, b in pts) + "Z"
    perles = ''.join(f'<circle cx="{cx + a * k:.0f}" cy="{cy + b * k:.0f}" r="{6 * k:.0f}"/>'
                     for a, b in ((-50, -24), (0, -41), (50, -24)))
    return (f'<g fill="{fill}"><path d="{d}"/>{perles}'
            f'<rect x="{cx - 50 * k:.0f}" y="{cy + 28 * k:.0f}" width="{w:.0f}" height="{11 * k:.0f}" rx="{4 * k:.0f}"/></g>')


def perfo(xp, y):
    return (f'<path fill="none" stroke="{FONCE}" stroke-width="5" stroke-dasharray="16 14" '
            f'd="M{xp} {y + 44}V{y + TH - 44}"/>')


def bord(x, y, xp):
    return f'<path d="{contour(x, y, xp)}" fill="none" stroke="{FONCE}" stroke-width="8"/>'


def recto():
    x, y, xp = X0, Y0, X0 + TW - TALON
    cm, ct = x + (TW - TALON) / 2, xp + TALON / 2 - 10      # centres du corps et du talon
    return (
        '<g id="RECTO">'
        f'<g id="RECTO_FOND"><path d="{contour(x, y, xp)}" fill="{CREME}"/>'
        f'<path d="{corps(x, y, xp)}" fill="url(#Cuivre)"/></g>'
        f'<g id="RECTO_VAGUE">{vague(x, y, xp)}</g>'
        f'<g id="RECTO_CONTOUR">{perfo(xp, y)}{bord(x, y, xp)}</g>'
        '<g id="RECTO_TEXTES">'
        + text(x + 290, y + 108, "GALETTE DES ROIS", 68, CREME, anchor="start")
        + text(x + 290, y + 172, f"Édition {ANNEE}", 52, CLAIR, HEROICA, "start", italic=True, bold=True)
        + text(cm, y + 485, "TICKET D'OR", 236, FONCE)
        + text(cm, y + 598, LOT_RECTO, 60, FONCE, HEROICA, italic=True, bold=True)
        + tirets(cm - 440, y + 578, "g", FONCE, 0.5) + tirets(cm + 440, y + 578, "d", FONCE, 0.5)
        + '</g>'
        '<g id="RECTO_TALON">'
        + couronne(ct, y + 95, 120, CREME)
        + ovale_prix(ct, y + 330, 128, 88, f"N°{NUMERO}", "cuivre", 84, -6)
        + text(ct, y + 505, f"SUR {TOTAL}", 62, CHOCO)
        + f'<rect x="{ct - 140:.0f}" y="{y + 545}" width="280" height="80" rx="40" fill="{CHOCO}"/>'
        + text(ct, y + 603, SEMAINE, 50, CREME)
        + '</g>'
        '<g id="RECTO_LOGO">' + image(ASSETS / "galzin-logo-hd.png", x + 70, y + 30, 195, 195, 900, id="logo-galzin-recto")
        + '</g></g>')


def verso():
    x, y, xp = X1, Y0, X1 + TALON
    cm, ct = xp + (TW - TALON) / 2, x + TALON / 2 + 10
    bx, by, bw, bh = ct - 130, y + 232, 260, 374             # zone code-barres (EAN-13 à 100 %, vertical)
    return (
        '<g id="VERSO">'
        f'<g id="VERSO_FOND"><path d="{contour(x, y, xp)}" fill="{CREME}"/></g>'
        f'<g id="VERSO_VAGUE">{vague(x, y, xp, miroir=True)}</g>'
        f'<g id="VERSO_CONTOUR">{perfo(xp, y)}{bord(x, y, xp)}</g>'
        '<g id="VERSO_TEXTES">'
        + text(cm, y + 138, "FÉLICITATIONS !", 116, CREME)
        + text(cm, y + 300, "Vous avez trouvé l'un des 10 tickets d'or", 46, CHOCO, HEROICA, bold=True)
        + text(cm, y + 354, "mis en jeu cette semaine chez Galzin.", 46, CHOCO, HEROICA, bold=True)
        + f'<g transform="rotate(-2 {cm:.0f} {y + 445})"><rect x="{xp + 75}" y="{y + 388}" width="{TW - TALON - 160}" '
          f'height="116" rx="40" fill="url(#OrangeRouge)"/></g>'
        + text(cm, y + 474, LOT_VERSO, 80, C["blanc"], rot=-2)
        + text(cm, y + 572, f"À présenter en caisse avant le  ....... / ....... / {ANNEE}", 38, CHOCO, HEROICA, bold=True)
        + text(cm, y + 622, "Offre valable une seule fois, sur présentation de ce ticket.", 24, CHOCO, HEROICA, italic=True)
        + text(cm, y + 654, "Non échangeable, non remboursable. Règlement du jeu disponible en boutique.", 24, CHOCO,
               HEROICA, italic=True)
        + '</g>'
        '<g id="VERSO_TALON">'
        + text(ct, y + 118, "TALON BOUTIQUE", 44, CREME)
        + f'<g id="CODE_BARRES"><rect x="{bx:.0f}" y="{by}" width="{bw}" height="{bh}" fill="{C["blanc"]}" '
          f'stroke="{C["caramel"]}" stroke-width="4" stroke-dasharray="16 12"/>'
        + text(ct - 12, by + bh / 2, "CODE-BARRES PROMO", 34, C["caramel"], rot=-90)
        + text(ct + 34, by + bh / 2, "à placer ici", 30, C["caramel"], HEROICA, italic=True, rot=-90)
        + '</g>'
        + text(ct, y + 652, "Conservé par la boutique", 24, CHOCO, HEROICA, italic=True)
        + '</g></g>')


def ticket():
    rep = ('<g id="REPERES">' + text(X0, 95, "RECTO — 150 × 70 mm", 44, "#8A8A8A", anchor="start")
           + text(X1, 95, "VERSO", 44, "#8A8A8A", anchor="start") + '</g>')
    return svg(W, H, rep + recto() + verso(), "Galzin - Ticket d'or galette des rois (recto-verso)")


if __name__ == "__main__":
    s = ticket()
    out = HERE / "galzin-ticket-or-recto-verso.svg"
    out.write_text(s, encoding="utf-8")
    print(f"{out.name} : {len(s) / 1e6:.1f} Mo")

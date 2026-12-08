"""Ticket à gratter Galzin — « Ticket d'or », galette des rois 2027 (150 x 70 mm, charte Galzin).

Usage : python3 build.py
  ->  galzin-ticket-a-gratter.svg        fichier de travail / imprimeur : RECTO_GAGNANT, RECTO_PERDANT, VERSO
  ->  apercus/galzin-ticket-a-gratter.svg  planche de présentation (ticket distribué, gratté gagnant, gratté perdant, verso)

Unités : 1 unité = 0,1 mm. Chaque face a 3 mm de fonds perdus et ses traits de coupe.
La zone à gratter est un calque à part (ZONE_A_GRATTER_…) : l'imprimeur la remplace par son encre à gratter.
Le résultat (GAGNÉ / PERDU) et le code de vérification sont dans SOUS_GRATTAGE_… : le code change à chaque
ticket (données variables fournies par codes.py).

SVG volontairement simple pour Illustrator : identifiants uniques, calques nommés, pas de dégradé sur le
texte, pas d'interlettrage, de masque, de filtre ni de paint-order.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import ASSETS, C, IMPACT, HEROICA, svg, text, image, tirets  # noqa: E402

TW, TH = 1500, 700          # format fini
PANNEAU = 460               # largeur du panneau crème « à gratter » (à droite du recto)
ZONE = (400, 170)           # zone à gratter : 40 x 17 mm, le rectangle standard des imprimeurs
FP = 30                     # fonds perdus

# ── CONTENU — à modifier ici
BANDEAU = ("L'ÉPIPHANIE CHEZ GALZIN", "Dimanche 10 janvier 2027")     # jour de distribution des tickets
ACCROCHE = "Un produit de l'Épiphanie au choix à gagner"
ACCROCHE_2_LIGNES = ("Un produit de l'Épiphanie", "au choix à gagner")
ETAPE_3 = ("Recevez votre QR code", "et choisissez votre cadeau")
CADEAU = "Votre cadeau : 1 produit de l'Épiphanie au choix"
CONTACT = "12 janvier 2027"          # dernier jour pour envoyer la photo
LIMITE = "17 janvier 2027 inclus"   # dernier jour pour retirer le cadeau                                    # dernier jour pour écrire et retirer le lot
EMAIL = "noah@galzin.fr"
CODE_EXEMPLE = {"gagnant": "GZ-7K4P-9QX2", "perdant": "GZ-3M8T-5HW6"}   # un code différent par ticket (codes.py)
MENTIONS = ("Tickets distribués le dimanche 10 janvier 2027 dans les boutiques Galzin, dans la limite des stocks. 25 tickets gagnants, un QR code par ticket.",
            f"Passé ces délais, le ticket est caduc. Règlement sur demande par e-mail à {EMAIL}. Votre e-mail sert uniquement à l'envoi du lot.")

FONCE, CHOCO, CREME, CLAIR = C["chocolat_fonce"], C["chocolat"], C["creme"], C["cuivre_clair"]
ARGENT = ('<defs><linearGradient id="Argent" x1="0" y1="0" x2="1" y2="1">'
          '<stop offset="0" stop-color="#A9A9A9"/><stop offset="0.45" stop-color="#E4E4E4"/>'
          '<stop offset="0.6" stop-color="#C9C9C9"/><stop offset="1" stop-color="#9C9C9C"/></linearGradient></defs>')


def vague(x, y, miroir=False):
    """Bandeau chocolat ondulé en haut du ticket (jusqu'aux fonds perdus) + liseré caramel."""
    pts = [(1500, 175), (1150, 270), (800, 140), (450, 210), (300, 240), (130, 245), (0, 222)]
    if miroir:
        pts = [(TW - px, py) for px, py in reversed(pts)]

    def courbe(dy):
        q = [(x + px, y + py + dy) for px, py in pts]
        return (f'L{q[0][0]} {q[0][1]}C{q[1][0]} {q[1][1]} {q[2][0]} {q[2][1]} {q[3][0]} {q[3][1]}'
                f'C{q[4][0]} {q[4][1]} {q[5][0]} {q[5][1]} {q[6][0]} {q[6][1]}')

    l, rt = x - FP, x + TW + FP
    bande = f'M{l} {y - FP}H{rt}V{y + pts[0][1]}{courbe(0)}H{l}Z'
    lisere = f'M{rt} {y + pts[0][1] + 26}{courbe(26)}H{l}'
    return (f'<path d="{bande}" fill="{CHOCO}"/>'
            f'<path d="{lisere}" fill="none" stroke="{C["caramel"]}" stroke-width="7"/>')


def couronne(cx, cy, w, fill):
    k = w / 100
    pts = [(-50, 22), (-50, -18), (-27, 4), (0, -34), (27, 4), (50, -18), (50, 22)]
    d = "M" + "L".join(f"{cx + a * k:.0f} {cy + b * k:.0f}" for a, b in pts) + "Z"
    perles = ''.join(f'<circle cx="{cx + a * k:.0f}" cy="{cy + b * k:.0f}" r="{6 * k:.0f}"/>'
                     for a, b in ((-50, -24), (0, -41), (50, -24)))
    return (f'<g fill="{fill}"><path d="{d}"/>{perles}'
            f'<rect x="{cx - 50 * k:.0f}" y="{cy + 28 * k:.0f}" width="{w:.0f}" height="{11 * k:.0f}" rx="{4 * k:.0f}"/></g>')


def coupe(x, y, k):
    """Traits de coupe aux quatre coins du format fini."""
    d = ""
    for cx, sx in ((x, -1), (x + TW, 1)):
        for cy, sy in ((y, -1), (y + TH, 1)):
            d += f"M{cx + sx * 45} {cy}h{sx * 45}M{cx} {cy + sy * 45}v{sy * 45}"
    return f'<g id="TRAITS_DE_COUPE_{k}"><path d="{d}" fill="none" stroke="#000000" stroke-width="2"/></g>'


def logo(x, y, s, k):
    return image(ASSETS / "galzin-logo-hd.png", x, y, s, s, 700, id=f"logo-galzin-{k}")


def recto(x, y, k, resultat, gratte=False):
    """resultat : "gagnant" ou "perdant" ; gratte=True masque l'encre à gratter (pour l'aperçu)."""
    K = k.upper()
    xp = x + TW - PANNEAU
    cm, ct = x + (TW - PANNEAU) / 2, xp + PANNEAU / 2
    zw, zh = ZONE
    zx, zy = ct - zw / 2, y + 322
    gagne = resultat == "gagnant"
    sous = (f'<g id="SOUS_GRATTAGE_{K}"><rect x="{zx:.0f}" y="{zy}" width="{zw}" height="{zh}" rx="20" fill="{C["blanc"]}" '
            f'stroke="{CHOCO}" stroke-width="4"/>'
            + text(ct, zy + 100, "GAGNÉ !" if gagne else "PERDU", 84, C["rouge"] if gagne else CHOCO)
            + text(ct, zy + 148, CODE_EXEMPLE[resultat], 40, FONCE) + '</g>')
    encre = (f'<g id="ZONE_A_GRATTER_{K}"><rect x="{zx:.0f}" y="{zy}" width="{zw}" height="{zh}" rx="20" fill="url(#Argent)" '
             f'stroke="#8C8C8C" stroke-width="4"/>'
             + couronne(ct - 140, zy + 84, 70, "#8C8C8C") + text(ct + 45, zy + 104, "GRATTEZ ICI", 52, "#7A7A7A") + '</g>')
    return (
        f'<g id="RECTO_{K}">'
        f'<g id="FOND_{K}"><rect x="{x - FP}" y="{y - FP}" width="{TW + 2 * FP}" height="{TH + 2 * FP}" fill="{CREME}"/>'
        f'<rect x="{x - FP}" y="{y - FP}" width="{TW - PANNEAU + FP}" height="{TH + 2 * FP}" fill="url(#Cuivre)"/></g>'
        f'<g id="VAGUE_{K}">{vague(x, y)}</g>'
        f'<g id="TEXTES_{K}">'
        + text(x + 290, y + 108, BANDEAU[0], 68, CREME, anchor="start")
        + text(x + 290, y + 170, BANDEAU[1], 48, CLAIR, HEROICA, "start", italic=True, bold=True)
        + text(cm, y + 478, "TICKET D'OR", 224, FONCE)
        + text(cm, y + 596, ACCROCHE, 46, FONCE, HEROICA, italic=True, bold=True)
        + tirets(cm - 432, y + 580, "g", FONCE, 0.4) + tirets(cm + 432, y + 580, "d", FONCE, 0.4)
        + couronne(ct, y + 95, 120, CREME)
        + text(ct, y + 296, "À GRATTER", 56, CHOCO)
        + text(ct, y + 560, "Gagné ?", 42, CHOCO, HEROICA, bold=True)
        + text(ct, y + 608, "Rendez-vous au dos", 36, CHOCO, HEROICA, italic=True, bold=True)
        + '</g>'
        + sous + ("" if gratte else encre)
        + f'<g id="LOGO_{K}">' + logo(x + 70, y + 30, 195, k) + '</g>'
        + coupe(x, y, K) + '</g>')


def verso(x, y, k="verso"):
    K = k.upper()
    cx = x + TW / 2
    etapes = [("1", "Prenez en photo", "votre ticket gratté"),
              ("2", "Envoyez-la au plus tard", f"le {CONTACT}"),
              ("3",) + ETAPE_3]
    cols = ""
    for (n, l1, l2), ex in zip(etapes, (x + 270, x + 750, x + 1230)):
        cols += (f'<circle cx="{ex}" cy="{y + 318}" r="40" fill="url(#OrangeRouge)"/>'
                 + text(ex, y + 340, n, 60, C["blanc"])
                 + text(ex, y + 402, l1, 36, CHOCO, HEROICA, bold=True)
                 + text(ex, y + 442, l2, 36, CHOCO, HEROICA, bold=True))
    return (
        f'<g id="{K}">'
        f'<g id="FOND_{K}"><rect x="{x - FP}" y="{y - FP}" width="{TW + 2 * FP}" height="{TH + 2 * FP}" fill="{CREME}"/></g>'
        f'<g id="VAGUE_{K}">{vague(x, y, miroir=True)}</g>'
        f'<g id="TEXTES_{K}">'
        + text(cx - 90, y + 140, "VOUS AVEZ GAGNÉ ?", 122, CREME)
        + cols
        + f'<g transform="rotate(-1.5 {cx:.0f} {y + 514})"><rect x="{cx - 390:.0f}" y="{y + 468}" width="780" height="92" rx="40" '
          f'fill="url(#OrangeRouge)"/></g>'
        + text(cx, y + 540, EMAIL, 72, C["blanc"], rot=-1.5)
        + text(cx, y + 608, f"{CADEAU}, à retirer jusqu'au {LIMITE}", 30, CHOCO, HEROICA, italic=True, bold=True)
        + text(cx, y + 642, MENTIONS[0], 21, CHOCO, HEROICA)
        + text(cx, y + 668, MENTIONS[1], 21, CHOCO, HEROICA)
        + '</g>'
        + f'<g id="LOGO_{K}">' + logo(x + TW - 235, y + 22, 170, k) + '</g>'
        + coupe(x, y, K) + '</g>')


def legende(x, y, t):
    return text(x, y - 105, t, 44, "#8A8A8A", anchor="start")


def fichier():
    x0, y0, pas = 130, 200, TW + 260
    W, H = x0 * 2 + pas * 2 + TW, y0 + TH + 130
    rep = ('<g id="REPERES">' + legende(x0, y0, "RECTO GAGNANT — 150 × 70 mm + 3 mm de fonds perdus")
           + legende(x0 + pas, y0, "RECTO PERDANT") + legende(x0 + 2 * pas, y0, "VERSO (identique pour tous)") + '</g>')
    return svg(W, H, ARGENT + rep + recto(x0, y0, "gagnant", "gagnant") + recto(x0 + pas, y0, "perdant", "perdant")
               + verso(x0 + 2 * pas, y0), "Galzin - Ticket à gratter galette des rois")


def planche():
    x0, y0, pas, py = 130, 200, TW + 260, TH + 280
    W, H = x0 * 2 + pas + TW, y0 + py + TH + 130
    rep = ('<g id="REPERES">' + legende(x0, y0, "RECTO — tel que distribué") + legende(x0 + pas, y0, "VERSO")
           + legende(x0, y0 + py, "Une fois gratté : GAGNANT") + legende(x0 + pas, y0 + py, "Une fois gratté : PERDANT") + '</g>')
    return svg(W, H, ARGENT + f'<rect width="{W}" height="{H}" fill="#F4F1EC"/>' + rep
               + recto(x0, y0, "distribue", "gagnant") + verso(x0 + pas, y0)
               + recto(x0, y0 + py, "gagnant", "gagnant", gratte=True) + recto(x0 + pas, y0 + py, "perdant", "perdant", gratte=True),
               "Galzin - Ticket à gratter : planche")


if __name__ == "__main__":
    for nom, contenu in (("galzin-ticket-a-gratter.svg", fichier()), ("apercus/galzin-ticket-a-gratter-planche.svg", planche())):
        (HERE / nom).write_text(contenu, encoding="utf-8")
        print(f"{nom} : {len(contenu) / 1e6:.1f} Mo")

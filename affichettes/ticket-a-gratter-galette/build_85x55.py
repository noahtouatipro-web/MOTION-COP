"""Ticket à gratter Galzin au format carte 85 x 55 mm — gabarit Mikoko « hologramme rectangle ».

Même composition que le ticket 150 x 70 (build.py) : bandeau chocolat en vague, « TICKET D'OR » sur cuivre à
gauche, panneau crème « À GRATTER » à droite, dos « VOUS AVEZ GAGNÉ ? » en trois étapes.

Usage : python3 build_85x55.py
  ->  imprimeur-85x55/galzin-ticket-verso.svg                   un fichier par face, au format 89 x 59 mm
      imprimeur-85x55/galzin-ticket-recto-perdant.svg           (format fini 85 x 55 + 2 mm de fonds perdus,
      imprimeur-85x55/galzin-ticket-recto-gagnant-01…25.svg      sans trait de coupe ni hologramme)
      imprimeur-85x55/controle-gabarit.svg                      contrôle : gabarit tracé + position de l'hologramme
  ->  galzin-ticket-a-gratter-85x55.svg                         fichier de travail : gagnant, perdant, verso
  ->  apercus/galzin-ticket-a-gratter-85x55-planche.svg         planche de présentation
  ->  apercus/galzin-ticket-a-gratter-85x55-gagnants.svg        les 25 gagnants côte à côte

Gabarit Mikoko (« Guide du jeu à gratter ») : format fini 85 x 55 mm, fond perdu 2 mm, format fini non
matérialisé, zone tranquille 3 mm sans texte ni logo, hologramme rectangle 40 x 17 mm, texte caché dans
36 x 13 mm maximum. Unités : 1 unité = 0,1 mm. Le contenu commun (dates, e-mail) se règle dans build.py.
"""
import sys
from pathlib import Path

from build import (ACCROCHE_2_LIGNES, ARGENT, BANDEAU, C, CONTACT, EMAIL, HEROICA, LIMITE,
                   couronne, image, svg, text, tirets)
from galzin_kit import ASSETS

HERE = Path(__file__).parent
TW, TH = 850, 550           # format fini
FP = 20                     # fonds perdus (2 mm)
CALME = 30                  # zone tranquille (3 mm)
ZONE = (400, 170)           # hologramme à gratter
TEXTE = (360, 130)          # texte caché : maximum
ZX, ZY = 415, 238           # coin haut-gauche de l'hologramme dans le format fini
CUIVRE_L = 385              # largeur de la partie cuivrée (à gauche)
GAGNANTS = 25
FONCE, CHOCO, CREME, CLAIR = C["chocolat_fonce"], C["chocolat"], C["creme"], C["cuivre_clair"]
MENTION_SANS_NUMERO = "2 000 tickets dont 25 gagnants. Passé ces délais, le ticket est caduc."
MENTIONS = (
    "Tickets distribués le dimanche 10 janvier 2027 dans les boutiques Galzin, dans la limite des stocks.",
    "2 000 tickets dont 25 gagnants numérotés de 1 à 25. Passé ces délais, le ticket est caduc.",
    f"Règlement sur demande par e-mail à {EMAIL}. Votre e-mail sert uniquement à l'envoi du lot.",
)


def vague(x, y, miroir=False):
    pts = [(850, 105), (650, 165), (455, 82), (255, 127), (170, 145), (75, 148), (0, 136)]
    if miroir:
        pts = [(TW - px, py) for px, py in reversed(pts)]

    def courbe(dy):
        q = [(x + px, y + py + dy) for px, py in pts]
        return (f'L{q[0][0]} {q[0][1]}C{q[1][0]} {q[1][1]} {q[2][0]} {q[2][1]} {q[3][0]} {q[3][1]}'
                f'C{q[4][0]} {q[4][1]} {q[5][0]} {q[5][1]} {q[6][0]} {q[6][1]}')

    l, rt = x - FP, x + TW + FP
    return (f'<path d="M{l} {y - FP}H{rt}V{y + pts[0][1]}{courbe(0)}H{l}Z" fill="{CHOCO}"/>'
            f'<path d="M{rt} {y + pts[0][1] + 17}{courbe(17)}H{l}" fill="none" stroke="{C["caramel"]}" stroke-width="5"/>')


def coupe(x, y, k):
    d = ""
    for cx, sx in ((x, -1), (x + TW, 1)):
        for cy, sy in ((y, -1), (y + TH, 1)):
            d += f"M{cx + sx * 35} {cy}h{sx * 35}M{cx} {cy + sy * 35}v{sy * 35}"
    return f'<g id="TRAITS_DE_COUPE_{k}"><path d="{d}" fill="none" stroke="#000000" stroke-width="2"/></g>'


def reperes(x, y, k, zone=False):
    """Contrôle du gabarit : format fini, zone tranquille (cyan), hologramme et texte caché (magenta)."""
    r = (f'<rect x="{x + CALME}" y="{y + CALME}" width="{TW - 2 * CALME}" height="{TH - 2 * CALME}" fill="none" '
         f'stroke="#00A0E0" stroke-width="3" stroke-dasharray="10 8"/>'
         f'<rect x="{x}" y="{y}" width="{TW}" height="{TH}" fill="none" stroke="#00A0E0" stroke-width="2"/>')
    if zone:
        zx, zy = x + ZX, y + ZY
        r += (f'<rect x="{zx}" y="{zy}" width="{ZONE[0]}" height="{ZONE[1]}" fill="none" stroke="#E000A0" stroke-width="3"/>'
              f'<rect x="{zx + (ZONE[0] - TEXTE[0]) / 2:.0f}" y="{zy + (ZONE[1] - TEXTE[1]) / 2:.0f}" width="{TEXTE[0]}" '
              f'height="{TEXTE[1]}" fill="none" stroke="#E000A0" stroke-width="3" stroke-dasharray="10 8"/>')
    return f'<g id="CONTROLE_GABARIT_{k}">{r}</g>'


def logo(x, y, s, k):
    return image(ASSETS / "galzin-logo-hd.png", x, y, s, s, 360, id=f"logo-galzin-{k}")


def recto(x, y, k, numero=None, hologramme=False, traits=True, controle=False):
    """numero : 1 à 25 pour un gagnant numéroté, "sans" pour un gagnant sans numéro, None pour un perdant.
    hologramme=True dessine la zone argentée
    (aperçu du ticket tel que distribué) ; les fichiers d'impression ne la contiennent pas."""
    K = k.upper()
    cm = x + CUIVRE_L / 2 + 5
    zw, zh = ZONE
    zx, zy = x + ZX, y + ZY
    zc = zx + zw / 2
    sous = (f'<g id="SOUS_GRATTAGE_{K}"><rect x="{zx + 10}" y="{zy + 10}" width="{zw - 20}" height="{zh - 20}" rx="10" '
            f'fill="{C["blanc"]}"/>'
            + (text(zc, zy + 116, "GAGNÉ !", 84, C["rouge"]) if numero == "sans"
               else text(zc, zy + 88, "GAGNÉ !", 66, C["rouge"]) + text(zc, zy + 140, f"N° {numero:02d}", 46, FONCE) if numero
               else text(zc, zy + 110, "PERDU", 70, CHOCO)) + '</g>')
    encre = (f'<g id="HOLOGRAMME_{K}"><rect x="{zx}" y="{zy}" width="{zw}" height="{zh}" rx="8" fill="url(#Argent)" '
             f'stroke="#8C8C8C" stroke-width="3"/>'
             + couronne(zc - 140, zy + 84, 70, "#8C8C8C") + text(zc + 45, zy + 104, "GRATTEZ ICI", 52, "#7A7A7A") + '</g>')
    return (
        f'<g id="RECTO_{K}">'
        f'<g id="FOND_{K}"><rect x="{x - FP}" y="{y - FP}" width="{TW + 2 * FP}" height="{TH + 2 * FP}" fill="{CREME}"/>'
        f'<rect x="{x - FP}" y="{y - FP}" width="{CUIVRE_L + FP}" height="{TH + 2 * FP}" fill="url(#Cuivre)"/></g>'
        f'<g id="VAGUE_{K}">{vague(x, y)}</g>'
        f'<g id="TEXTES_{K}">'
        + text(x + 168, y + 76, BANDEAU[0], 44, CREME, anchor="start")
        + text(x + 168, y + 109, BANDEAU[1], 28, CLAIR, HEROICA, "start", italic=True, bold=True)
        + couronne(x + 748, y + 70, 84, CREME)
        + text(cm, y + 280, "TICKET", 124, FONCE)
        + text(cm, y + 434, "D'OR", 170, FONCE)
        + text(cm, y + 470, ACCROCHE_2_LIGNES[0], 23, FONCE, HEROICA, italic=True, bold=True)
        + text(cm, y + 498, ACCROCHE_2_LIGNES[1], 23, FONCE, HEROICA, italic=True, bold=True)
        + tirets(cm - 108, y + 491, "g", FONCE, 0.2) + tirets(cm + 108, y + 491, "d", FONCE, 0.2)
        + text(zc, y + 218, "À GRATTER", 40, CHOCO)
        + text(zc, y + 458, "Gagné ?", 30, CHOCO, HEROICA, bold=True)
        + text(zc, y + 492, "Rendez-vous au dos", 25, CHOCO, HEROICA, italic=True, bold=True)
        + '</g>'
        + sous + (encre if hologramme else "")
        + f'<g id="LOGO_{K}">' + logo(x + 42, y + 30, 112, k) + '</g>'
        + (coupe(x, y, K) if traits else "") + (reperes(x, y, K, zone=True) if controle else "") + '</g>')


def verso(x, y, k="verso", traits=True, controle=False, mentions=MENTIONS):
    K = k.upper()
    cx = x + TW / 2
    etapes = [("1", "Prenez en photo", "votre ticket gratté"),
              ("2", "Envoyez-la au plus tard", f"le {CONTACT}"),
              ("3", "Recevez votre code et", "commandez sur galzin.fr")]
    cols = ""
    for (n, l1, l2), ex in zip(etapes, (x + 150, x + 420, x + 690)):
        cols += (f'<circle cx="{ex}" cy="{y + 200}" r="25" fill="url(#OrangeRouge)"/>'
                 + text(ex, y + 214, n, 38, C["blanc"])
                 + text(ex, y + 254, l1, 21, CHOCO, HEROICA, bold=True)
                 + text(ex, y + 279, l2, 21, CHOCO, HEROICA, bold=True))
    return (
        f'<g id="{K}">'
        f'<g id="FOND_{K}"><rect x="{x - FP}" y="{y - FP}" width="{TW + 2 * FP}" height="{TH + 2 * FP}" fill="{CREME}"/></g>'
        f'<g id="VAGUE_{K}">{vague(x, y, miroir=True)}</g>'
        f'<g id="TEXTES_{K}">'
        + text(x + 350, y + 100, "VOUS AVEZ GAGNÉ ?", 66, CREME)
        + cols
        + f'<g transform="rotate(-1.5 {cx:.0f} {y + 329})"><rect x="{cx - 225:.0f}" y="{y + 301}" width="450" height="56" rx="26" '
          f'fill="url(#OrangeRouge)"/></g>'
        + text(cx, y + 345, EMAIL, 45, C["blanc"], rot=-1.5)
        + text(cx, y + 402, f"Cadeau à retirer en boutique jusqu'au {LIMITE}", 22, CHOCO, HEROICA, italic=True, bold=True)
        + text(cx, y + 442, mentions[0], 17, CHOCO, HEROICA)
        + text(cx, y + 466, mentions[1], 17, CHOCO, HEROICA)
        + text(cx, y + 490, mentions[2], 17, CHOCO, HEROICA)
        + '</g>'
        + f'<g id="LOGO_{K}">' + logo(x + TW - 142, y + 30, 100, k) + '</g>'
        + (coupe(x, y, K) if traits else "") + (reperes(x, y, K) if controle else "") + '</g>')


def legende(x, y, t):
    return text(x, y - 85, t, 30, "#8A8A8A", anchor="start")


def impression(contenu, titre):
    """Une face seule : document de 89 x 59 mm (fonds perdus compris), sans trait de coupe."""
    return svg(TW + 2 * FP, TH + 2 * FP, contenu, titre)


def fichier():
    x0, y0, pas = 110, 150, TW + 200
    W, H = x0 * 2 + pas * 2 + TW, y0 + TH + 110
    rep = ('<g id="REPERES">' + legende(x0, y0, "RECTO GAGNANT (exemple) — 85 × 55 mm + 2 mm de fonds perdus")
           + legende(x0 + pas, y0, "RECTO PERDANT") + legende(x0 + 2 * pas, y0, "VERSO (identique pour tous)") + '</g>')
    return svg(W, H, rep + recto(x0, y0, "gagnant", 7) + recto(x0 + pas, y0, "perdant") + verso(x0 + 2 * pas, y0),
               "Galzin - Ticket à gratter galette des rois 85 x 55")


def planche(controle=False):
    x0, y0, pas, py = 110, 150, TW + 200, TH + 220
    W, H = x0 * 2 + pas + TW, y0 + py + TH + 110
    rep = ('<g id="REPERES">' + legende(x0, y0, "RECTO — tel que distribué") + legende(x0 + pas, y0, "VERSO")
           + legende(x0, y0 + py, "Une fois gratté : GAGNANT") + legende(x0 + pas, y0 + py, "Une fois gratté : PERDANT") + '</g>')
    return svg(W, H, ARGENT + f'<rect width="{W}" height="{H}" fill="#F4F1EC"/>' + rep
               + recto(x0, y0, "distribue", 7, hologramme=True, controle=controle) + verso(x0 + pas, y0, controle=controle)
               + recto(x0, y0 + py, "gagnant", 7, controle=controle)
               + recto(x0 + pas, y0 + py, "perdant", controle=controle),
               "Galzin - Ticket à gratter 85 x 55 : planche")


def gagnants():
    """Aperçu des 25 rectos gagnants, 5 par ligne."""
    pas, py, m = TW + 90, TH + 90, 70
    W, H = m * 2 + pas * 4 + TW, m * 2 + py * 4 + TH
    corps = f'<rect width="{W}" height="{H}" fill="#F4F1EC"/>'
    for n in range(1, GAGNANTS + 1):
        corps += recto(m + pas * ((n - 1) % 5), m + py * ((n - 1) // 5), f"gagnant-{n:02d}", n, traits=False)
    return svg(W, H, corps, "Galzin - Ticket à gratter 85 x 55 : les 25 gagnants")


if __name__ == "__main__":
    if sys.argv[1:] == ["simple"]:              # python3 build_85x55.py simple : un gagnant sans numéro, un perdant, le verso
        d = "imprimeur-85x55-simple"
        (HERE / d).mkdir(exist_ok=True)
        sans = (MENTIONS[0], MENTION_SANS_NUMERO, MENTIONS[2])
        sorties = [(f"{d}/galzin-ticket-recto-gagnant.svg",
                    impression(recto(FP, FP, "gagnant", "sans", traits=False), "Galzin - Ticket à gratter - recto gagnant")),
                   (f"{d}/galzin-ticket-recto-perdant.svg",
                    impression(recto(FP, FP, "perdant", traits=False), "Galzin - Ticket à gratter - recto perdant")),
                   (f"{d}/galzin-ticket-verso.svg",
                    impression(verso(FP, FP, traits=False, mentions=sans), "Galzin - Ticket à gratter - verso"))]
    elif len(sys.argv) > 1:                     # python3 build_85x55.py <fichier.svg> : planche avec le gabarit tracé
        sorties = [(sys.argv[1], planche(controle=True))]
    else:
        d = "imprimeur-85x55"
        (HERE / d).mkdir(exist_ok=True)
        sorties = [("galzin-ticket-a-gratter-85x55.svg", fichier()),
                   ("apercus/galzin-ticket-a-gratter-85x55-planche.svg", planche()),
                   ("apercus/galzin-ticket-a-gratter-85x55-gagnants.svg", gagnants()),
                   (f"{d}/galzin-ticket-verso.svg", impression(verso(FP, FP, traits=False), "Galzin - Ticket à gratter - verso")),
                   (f"{d}/galzin-ticket-recto-perdant.svg",
                    impression(recto(FP, FP, "perdant", traits=False), "Galzin - Ticket à gratter - recto perdant")),
                   (f"{d}/controle-gabarit.svg", planche(controle=True))]
        sorties += [(f"{d}/galzin-ticket-recto-gagnant-{n:02d}.svg",
                     impression(recto(FP, FP, f"gagnant-{n:02d}", n, traits=False),
                                f"Galzin - Ticket à gratter - recto gagnant n° {n:02d}"))
                    for n in range(1, GAGNANTS + 1)]
    for nom, contenu in sorties:
        Path(HERE / nom if not Path(nom).is_absolute() else nom).write_text(contenu, encoding="utf-8")
    print(f"{len(sorties)} fichiers, dont le plus lourd : {max(len(c) for _, c in sorties) / 1e6:.2f} Mo")

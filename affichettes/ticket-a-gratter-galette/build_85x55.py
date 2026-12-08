"""Ticket à gratter Galzin au format carte 85 x 55 mm — gabarit Mikoko « hologramme rectangle ».

Usage : python3 build_85x55.py
  ->  galzin-ticket-a-gratter-85x55.svg                  RECTO_GAGNANT, RECTO_PERDANT, VERSO (fichier de travail / imprimeur)
  ->  apercus/galzin-ticket-a-gratter-85x55-planche.svg  planche de présentation

Gabarit Mikoko (« Guide du jeu à gratter ») : format fini 85 x 55 mm, fond perdu 2 mm, zone tranquille
3 mm sans texte ni logo, hologramme à gratter rectangle 40 x 17 mm, texte caché dans 36 x 13 mm maximum.
Unités : 1 unité = 0,1 mm. Le contenu (accroche, e-mail, codes d'exemple) se règle dans build.py.
"""
import sys
from pathlib import Path

from build import (ACCROCHE_2_LIGNES, ARGENT, BANDEAU, C, CONTACT, EMAIL, HEROICA, LIMITE, NUMERO_EXEMPLE,
                   couronne, image, svg, text, tirets)
from galzin_kit import ASSETS

HERE = Path(__file__).parent
TW, TH = 850, 550           # format fini
FP = 20                     # fonds perdus (2 mm)
CALME = 30                  # zone tranquille (3 mm)
ZONE = (400, 170)           # hologramme à gratter
TEXTE = (360, 130)          # texte caché : maximum
FONCE, CHOCO, CREME, CLAIR = C["chocolat_fonce"], C["chocolat"], C["creme"], C["cuivre_clair"]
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


def reperes(x, y, k, zone=None):
    """Contrôle du gabarit (aperçu de vérification seulement) : zone tranquille et zone de texte caché."""
    r = (f'<rect x="{x + CALME}" y="{y + CALME}" width="{TW - 2 * CALME}" height="{TH - 2 * CALME}" fill="none" '
         f'stroke="#00A0E0" stroke-width="3" stroke-dasharray="10 8"/>'
         f'<rect x="{x}" y="{y}" width="{TW}" height="{TH}" fill="none" stroke="#00A0E0" stroke-width="2"/>')
    if zone:
        zx, zy = zone
        r += (f'<rect x="{zx + (ZONE[0] - TEXTE[0]) / 2:.0f}" y="{zy + (ZONE[1] - TEXTE[1]) / 2:.0f}" width="{TEXTE[0]}" '
              f'height="{TEXTE[1]}" fill="none" stroke="#E000A0" stroke-width="3" stroke-dasharray="10 8"/>')
    return f'<g id="CONTROLE_GABARIT_{k}">{r}</g>'


def logo(x, y, s, k):
    return image(ASSETS / "galzin-logo-hd.png", x, y, s, s, 600, id=f"logo-galzin-{k}")


def recto(x, y, k, resultat, gratte=False, controle=False):
    K = k.upper()
    cx = x + TW / 2
    zw, zh = ZONE
    zx, zy = x + 420, y + 345
    zc = zx + zw / 2
    gagne = resultat == "gagnant"
    panneau = (f'M{x + 395} {y + TH + FP}V{y + 355}A30 30 0 0 1 {x + 425} {y + 325}H{x + TW + FP}V{y + TH + FP}Z')
    sous = (f'<g id="SOUS_GRATTAGE_{K}"><rect x="{zx}" y="{zy}" width="{zw}" height="{zh}" fill="{C["blanc"]}"/>'
            + (text(zc, zy + 90, "GAGNÉ !", 74, C["rouge"]) + text(zc, zy + 140, NUMERO_EXEMPLE, 44, FONCE) if gagne
               else text(zc, zy + 112, "PERDU", 74, CHOCO)) + '</g>')
    encre = (f'<g id="ZONE_A_GRATTER_{K}"><rect x="{zx}" y="{zy}" width="{zw}" height="{zh}" rx="8" fill="url(#Argent)" '
             f'stroke="#8C8C8C" stroke-width="3"/>'
             + couronne(zc - 140, zy + 84, 70, "#8C8C8C") + text(zc + 45, zy + 104, "GRATTEZ ICI", 52, "#7A7A7A") + '</g>')
    return (
        f'<g id="RECTO_{K}">'
        f'<g id="FOND_{K}"><rect x="{x - FP}" y="{y - FP}" width="{TW + 2 * FP}" height="{TH + 2 * FP}" fill="url(#Cuivre)"/>'
        f'<path d="{panneau}" fill="{CREME}"/></g>'
        f'<g id="VAGUE_{K}">{vague(x, y)}</g>'
        f'<g id="TEXTES_{K}">'
        + text(x + 172, y + 76, BANDEAU[0], 44, CREME, anchor="start")
        + text(x + 172, y + 109, BANDEAU[1], 28, CLAIR, HEROICA, "start", italic=True, bold=True)
        + couronne(x + 742, y + 72, 84, CREME)
        + text(cx, y + 302, "TICKET D'OR", 160, FONCE)
        + text(x + 215, y + 384, ACCROCHE_2_LIGNES[0], 28, FONCE, HEROICA, italic=True, bold=True)
        + text(x + 215, y + 424, ACCROCHE_2_LIGNES[1], 28, FONCE, HEROICA, italic=True, bold=True)
        + tirets(x + 78, y + 415, "g", FONCE, 0.28) + tirets(x + 352, y + 415, "d", FONCE, 0.28)
        + text(x + 215, y + 494, "Gagné ? Rendez-vous au dos", 24, CHOCO, HEROICA, bold=True)
        + '</g>'
        + sous + ("" if gratte else encre)
        + f'<g id="LOGO_{K}">' + logo(x + 42, y + 30, 112, k) + '</g>'
        + coupe(x, y, K) + (reperes(x, y, K, (zx, zy)) if controle else "") + '</g>')


def verso(x, y, k="verso", controle=False):
    K = k.upper()
    cx = x + TW / 2
    lignes = [("1", y + 198, "Prenez en photo votre ticket gratté"),
              ("2", y + 254, f"Envoyez-la au plus tard le {CONTACT} à"),
              ("3", y + 364, "Recevez votre code et commandez sur galzin.fr")]
    etapes = ""
    for n, cy, t in lignes:
        etapes += (f'<circle cx="{x + 78}" cy="{cy}" r="23" fill="url(#OrangeRouge)"/>'
                   + text(x + 78, cy + 14, n, 38, C["blanc"])
                   + text(x + 120, cy + 11, t, 30, CHOCO, HEROICA, "start", bold=True))
    return (
        f'<g id="{K}">'
        f'<g id="FOND_{K}"><rect x="{x - FP}" y="{y - FP}" width="{TW + 2 * FP}" height="{TH + 2 * FP}" fill="{CREME}"/></g>'
        f'<g id="VAGUE_{K}">{vague(x, y, miroir=True)}</g>'
        f'<g id="TEXTES_{K}">'
        + text(x + 350, y + 100, "VOUS AVEZ GAGNÉ ?", 66, CREME)
        + etapes
        + f'<rect x="{x + 120}" y="{y + 281}" width="420" height="54" rx="27" fill="url(#OrangeRouge)"/>'
        + text(x + 330, y + 324, EMAIL, 44, C["blanc"])
        + text(x + 120, y + 404, f"Retrait dans la boutique de votre choix jusqu'au {LIMITE}", 23, CHOCO, HEROICA, "start", italic=True, bold=True)
        + text(cx, y + 446, MENTIONS[0], 17, CHOCO, HEROICA)
        + text(cx, y + 470, MENTIONS[1], 17, CHOCO, HEROICA)
        + text(cx, y + 494, MENTIONS[2], 17, CHOCO, HEROICA)
        + '</g>'
        + f'<g id="LOGO_{K}">' + logo(x + TW - 142, y + 30, 100, k) + '</g>'
        + coupe(x, y, K) + (reperes(x, y, K) if controle else "") + '</g>')


def legende(x, y, t):
    return text(x, y - 85, t, 30, "#8A8A8A", anchor="start")


def fichier():
    x0, y0, pas = 110, 150, TW + 200
    W, H = x0 * 2 + pas * 2 + TW, y0 + TH + 110
    rep = ('<g id="REPERES">' + legende(x0, y0, "RECTO GAGNANT — 85 × 55 mm + 2 mm de fonds perdus")
           + legende(x0 + pas, y0, "RECTO PERDANT") + legende(x0 + 2 * pas, y0, "VERSO (identique pour tous)") + '</g>')
    return svg(W, H, ARGENT + rep + recto(x0, y0, "gagnant", "gagnant") + recto(x0 + pas, y0, "perdant", "perdant")
               + verso(x0 + 2 * pas, y0), "Galzin - Ticket à gratter galette des rois 85 x 55")


def planche(controle=False):
    x0, y0, pas, py = 110, 150, TW + 200, TH + 220
    W, H = x0 * 2 + pas + TW, y0 + py + TH + 110
    rep = ('<g id="REPERES">' + legende(x0, y0, "RECTO — tel que distribué") + legende(x0 + pas, y0, "VERSO")
           + legende(x0, y0 + py, "Une fois gratté : GAGNANT") + legende(x0 + pas, y0 + py, "Une fois gratté : PERDANT") + '</g>')
    return svg(W, H, ARGENT + f'<rect width="{W}" height="{H}" fill="#F4F1EC"/>' + rep
               + recto(x0, y0, "distribue", "gagnant", controle=controle) + verso(x0 + pas, y0, controle=controle)
               + recto(x0, y0 + py, "gagnant", "gagnant", gratte=True, controle=controle)
               + recto(x0 + pas, y0 + py, "perdant", "perdant", gratte=True, controle=controle),
               "Galzin - Ticket à gratter 85 x 55 : planche")


if __name__ == "__main__":
    sorties = [("galzin-ticket-a-gratter-85x55.svg", fichier()),
               ("apercus/galzin-ticket-a-gratter-85x55-planche.svg", planche())]
    if len(sys.argv) > 1:                       # python3 build_85x55.py <fichier.svg> : planche avec le gabarit tracé
        sorties = [(sys.argv[1], planche(controle=True))]
    for nom, contenu in sorties:
        Path(HERE / nom if not Path(nom).is_absolute() else nom).write_text(contenu, encoding="utf-8")
        print(f"{nom} : {len(contenu) / 1e6:.1f} Mo")

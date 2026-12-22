"""Épiphanie 2027 — affichettes A5, compositions variées (demande de Noah : « pas toujours les mêmes formes »).
Chaque affichette a sa propre structure : chocolat en haut / crème en bas, grand rond, vague verticale, diagonale.
Usage : python3 build_creatif.py   (la version « vague classique » galette + cidre reste dans build.py)"""
import math
from build import (HERE, IMG, W, H, CH, CR, CJ, ALCOOL, HEROICA, slab, impact_ajuste, feve, ombre, eclat,
                   text, image, logo, ovale_prix, motif, svg)

def fond(forme, extra=""):
    """Crème + motif partout, puis la zone chocolat `forme` (n'importe quel tracé fermé) avec liseré cuivré."""
    return (f'<defs><radialGradient id="CHOCO_CHAUD" cx="0.5" cy="0.5" r="0.75"><stop offset="0" stop-color="#7A4426"/>'
            f'<stop offset="0.55" stop-color="#4A2A1C"/><stop offset="1" stop-color="{CH}"/></radialGradient>'
            f'<radialGradient id="OMBRE"><stop offset="0" stop-color="#140904" stop-opacity="0.9"/><stop offset="1" stop-color="#140904" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="CLIP_PAGE"><rect width="{W}" height="{H}"/></clipPath><clipPath id="CLIP_FORME"><path d="{forme}"/></clipPath></defs>'
            f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/><g clip-path="url(#CLIP_PAGE)"><g transform="scale(0.5)">{motif(W * 2, H * 2, pas=400, trait=6)}</g></g></g>'
            f'<g id="FORME" clip-path="url(#CLIP_PAGE)"><path d="{forme}" fill="none" stroke="url(#Cuivre2027)" stroke-width="48"/><path d="{forme}" fill="url(#CHOCO_CHAUD)"/>'
            f'<g clip-path="url(#CLIP_FORME)" opacity="0.5"><g transform="scale(0.5)">{motif(W * 2, H * 2, couleur="#5A3423", pas=400, trait=6, id="MOTIF_CHOCOLAT")}</g></g>{extra}</g>')

def mentions(couleur, alcool=False, x=W / 2, anchor="middle"):
    return ((text(x, 2035, ALCOOL, 29, couleur, HEROICA, anchor=anchor) if alcool else "")
            + text(x, 2078, "Photos non contractuelles", 23, couleur, HEROICA, anchor=anchor, italic=True))

def royaume_cidre():
    """Inversée : chocolat en haut, crème en bas. Titre sur deux lignes calé à gauche, bouteille sur toute la hauteur à droite."""
    forme = f"M0 0 H{W} V1290 C 1150 1500, 520 1180, 0 1420 Z"
    c = impact_ajuste("OFFERT !", 900)
    b = [fond(forme), '<g id="TEXTES">', slab(80, 175, "Pour l'Épiphanie, chez Galzin…", 78, CJ, "start"),
         text(80, 215 + c * 0.80, "CIDRE", c, CR, anchor="start"), text(80, 215 + c * 1.72, "OFFERT !", c, CR, anchor="start"),
         slab(80, 215 + c * 1.72 + 105, "pour l'achat d'un royaume", 70, CJ, "start"), '</g>',
         '<g id="PHOTOS" clip-path="url(#CLIP_PAGE)">', ombre(520, 1590, 600, 80, 0.45),
         image(IMG / "royaume.png", -110, 890, 1180, 780, 1400, id="royaume"), ombre(1235, 1735, 220, 42, 0.5),
         image(IMG / "cidre-val-de-rance.png", 1070, 400, 345, 1350, 1000, id="cidre"), '</g>',
         '<g id="PRIX">', ovale_prix(370, 1850, 290, 125, "19,90€", size=95, rot=-5),
         slab(700, 1830, "Le royaume", 54, CH, "start"), slab(700, 1895, "+ la bouteille offerte", 54, CH, "start"), '</g>',
         f'<g id="LOGO_MENTIONS">{logo(1230, 1785, 200)}{mentions(CH, alcool=True, x=80, anchor="start")}</g>']
    return "\n".join(b)

def feves_collection():
    """Grand rond chocolat au centre, la galette dedans, les dix fèves en ronde sur le bas du cercle."""
    cx, cy, r = W / 2, 1130, 600
    forme = f"M{cx - r} {cy} a{r} {r} 0 1 0 {2 * r} 0 a{r} {r} 0 1 0 {-2 * r} 0 Z"
    ronde = ""
    for i, n in enumerate([1, 5, 3, 9, 6, 2, 8, 4, 10, 7]):
        a = math.radians(168 - i * 156 / 9)
        ronde += feve(n, cx + (r + 75) * math.cos(a), cy + (r + 75) * math.sin(a) + 95, 205 if i % 2 else 225, (i % 3 - 1) * 4)
    c = impact_ajuste("LES FÈVES MINIONS", W - 160)
    b = [fond(forme), '<g id="PHOTOS" clip-path="url(#CLIP_PAGE)">', ombre(cx, 1330, 430, 65),
         image(IMG / "galette-feves-minions.png", 300, 660, 880, 745, 1100, id="galette-feves"), '</g>',
         f'<g id="FEVES">{ronde}</g>', '<g id="TEXTES">', slab(W / 2, 150, "Cette année, dans nos galettes…", 80, CH),
         text(W / 2, 185 + c * 0.82, "LES FÈVES MINIONS", c, CH),
         slab(W / 2, 185 + c * 0.82 + 90, "10 fèves à collectionner !", 66, CH),
         text(W / 2, 1985, "LAQUELLE SERA DANS VOTRE PART ?", 64, CH, spacing=2), '</g>',
         f'<g id="LOGO_MENTIONS">{logo(1195, 500, 230)}{mentions(CH)}</g>']
    return "\n".join(b)

def tarifs():
    """Vague verticale : colonne chocolat à gauche avec la carte, galettes qui sortent du bord droit sur la crème."""
    forme = "M0 0 H930 C 1090 420, 800 900, 900 1400 C 960 1700, 1010 1900, 900 2100 H0 Z"
    lignes = [("FRANGIPANE", None), ("Individuelle", "3,80€"), ("20 cm", "17,90€"), ("24 cm", "19,90€"), ("28 cm", "25,90€"),
              ("POMMES", None), ("20 cm", "17,90€"), ("NUTELLA", None), ("20 cm", "17,90€"), ("ROYAUME", None), ("400 g", "19,90€")]
    c = impact_ajuste("NOS GALETTES", 760)
    b = [fond(forme), '<g id="PHOTOS" clip-path="url(#CLIP_PAGE)">', ombre(1230, 820, 420, 60, 0.35), ombre(1180, 1640, 420, 60, 0.35),
         image(IMG / "galette-feuille-1.png", 850, 330, 900, 650, 1100, id="galette-1"),
         image(IMG / "galette-losanges-2.png", 850, 1150, 900, 680, 1100, id="galette-2"),
         feve(9, 1050, 1010, 215, -4), feve(6, 1235, 1050, 230, 4), feve(3, 1395, 1020, 205, -3), '</g>', '<g id="TEXTES">',
         slab(80, 150, "Pour l'Épiphanie…", 80, CJ, "start"),
         text(80, 185 + c * 0.80, "NOS GALETTES", c, CR, anchor="start"), text(80, 185 + c * 1.72, "DES ROIS", c, CR, anchor="start"),
         slab(80, 185 + c * 1.72 + 85, "Faites maison, 100 % pur beurre", 50, CJ, "start")]
    y = 185 + c * 1.72 + 180
    for nom, px in lignes:
        if px is None:
            y += 48
            b.append(text(80, y, nom, 90, CJ, anchor="start", spacing=2)); y += 94
        else:
            b.append(slab(100, y, nom, 70, CR, "start"))
            b.append(f'<line x1="480" y1="{y - 16:.0f}" x2="560" y2="{y - 14:.0f}" stroke="{CR}" stroke-width="5" stroke-dasharray="4 16" stroke-linecap="round"/>')
            b.append(slab(800, y, px, 76, CJ, "end")); y += 96
    b += ['</g>', '<g id="PICTOS">' + eclat(1200, 1900, 175, rot=-10) + '</g>',
          '<g transform="rotate(-10 1200 1900)">' + text(1200, 1880, "FÈVES", 58, CH) + text(1200, 1932, "LES MINIONS", 40, CH) + '</g>',
          f'<g id="LOGO_MENTIONS">{logo(1215, 60, 210)}{mentions(CR, x=80, anchor="start")}</g>']
    return "\n".join(b)

def deux_galettes():
    """Diagonale : crème en haut, chocolat en bas, coupés en biais. Tous les textes du haut penchés comme la coupe."""
    forme = f"M0 1210 L{W} 950 V{H} H0 Z"
    c = impact_ajuste("2 GALETTES", 1180)
    b = [fond(forme), '<g id="TEXTES" transform="rotate(-10 740 620)">',
         slab(740, 300, "Plus on est de fous…", 92, CH), text(740, 330 + c * 0.80, "2 GALETTES", c, CH),
         slab(740, 330 + c * 0.80 + 95, "Les deux galettes de 20 cm", 62, CH),
         slab(740, 330 + c * 0.80 + 170, "Frangipane, pommes ou Nutella", 62, CH), '</g>',
         '<g id="PHOTOS" clip-path="url(#CLIP_PAGE)">', ombre(780, 1740, 700, 90),
         image(IMG / "galette-feuille-2.png", 560, 930, 1040, 770, 1150, id="galette-2"),
         image(IMG / "galette-losanges-2.png", -110, 1070, 1000, 750, 1150, id="galette-1"),
         feve(8, 430, 1190, 235, -4), feve(1, 1130, 1010, 225, 3), '</g>',
         '<g id="PRIX">', ovale_prix(1090, 1890, 320, 140, "33€", size=140, rot=-10),
         '<g transform="rotate(-10 370 1960)">' + text(370, 1950, "LES 2 POUR", 84, CJ) + slab(370, 2020, "au lieu de 35,80€", 54, CR) + '</g>', '</g>',
         f'<g id="LOGO_MENTIONS">{logo(45, 45, 200)}{mentions(CR, x=W - 60, anchor="end")}</g>']
    return "\n".join(b)

if __name__ == "__main__":
    for nom, f in (("royaume-cidre-offert", royaume_cidre), ("feves-a-collectionner", feves_collection),
                   ("tarifs-galettes", tarifs), ("offre-2-galettes", deux_galettes)):
        p = HERE / f"galzin-epiphanie-{nom}-A5.svg"
        p.write_text(svg(W, H, f(), f"Galzin - Epiphanie 2027 - {nom} A5"), encoding="utf-8"); print(p.name)

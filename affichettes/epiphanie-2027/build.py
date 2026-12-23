"""Épiphanie 2027 — affichettes A5 Galzin × fèves Les Minions. Usage : python3 build.py
Prix : affichettes/_kit-galzin/NOUVEAUX_TARIFS_2026.xlsx (D240 + cidre 19,90 € ; D280 + cidre 25,90 € ; royaume 400 g + cidre 19,90 €)."""
import sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "../../.claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, HEROICA, svg, text, image, logo, ovale_prix, motif

CH, CR, CJ = C["chocolat_2027"], C["creme_2027"], C["creme_jaune_2027"]
W, H = 1480, 2100
E = 0.82   # Eroika Slab réelle (Illustrator du client) = 1,37 x Zilla : corps réduits pour garder la même largeur
IMG = HERE / "images"
ALCOOL = "L'abus d'alcool est dangereux pour la santé, à consommer avec modération."

def slab(x, y, t, s, fill, anchor="middle"):
    return text(x, y, t, s * E, fill, HEROICA, anchor=anchor, italic=True, bold=True)

def impact_ajuste(txt, large):
    f = HERE / "../../.claude/skills/galzin-da/assets/fonts-apercu/Impact.TTF"
    if f.exists():
        from PIL import ImageFont
        return 1000 * large / ImageFont.truetype(str(f), 1000).getlength(txt)
    return large / (len(txt) * 0.56)

def feve(n, cx, bas, h, rot=0):
    """Fève posée : (cx, bas) = milieu du socle."""
    from PIL import Image
    w0, h0 = Image.open(IMG / f"feve-{n:02d}.png").size
    w = h * w0 / h0
    return image(IMG / f"feve-{n:02d}.png", cx - w / 2, bas - h, w, h, 420, rot=rot, id=f"feve-{n:02d}")

def ombre(cx, cy, rx, ry, o=0.5):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#OMBRE)" opacity="{o}"/>'

def fond(courbe):
    return (f'<defs><radialGradient id="CHOCO_CHAUD" cx="0.5" cy="0.5" r="0.75"><stop offset="0" stop-color="#7A4426"/>'
            f'<stop offset="0.55" stop-color="#4A2A1C"/><stop offset="1" stop-color="{CH}"/></radialGradient>'
            f'<radialGradient id="OMBRE"><stop offset="0" stop-color="#140904" stop-opacity="0.9"/><stop offset="1" stop-color="#140904" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="CLIP_PAGE"><rect width="{W}" height="{H}"/></clipPath><clipPath id="CLIP_COURBE"><path d="{courbe}"/></clipPath></defs>'
            f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/><g clip-path="url(#CLIP_PAGE)"><g transform="scale(0.5)">{motif(W * 2, 2000, pas=400, trait=6)}</g></g></g>'
            f'<g id="COURBE"><path d="{courbe}" fill="url(#Cuivre2027)" transform="translate(0 -26)"/><path d="{courbe}" fill="url(#CHOCO_CHAUD)"/>'
            f'<g clip-path="url(#CLIP_COURBE)" opacity="0.5"><g transform="scale(0.5)">{motif(W * 2, 3000, couleur="#5A3423", pas=400, trait=6, y0=1300, id="MOTIF_CHOCOLAT")}</g></g></g>')

def larg(txt, corps):
    """Largeur réelle d'un texte Impact (vraie police si disponible)."""
    return corps * (W - 0) / impact_ajuste(txt, W) if txt else 0

def couronne(cx, cy, w, rot=0):
    """Petite couronne des rois, dessinée (cuivre, contour chocolat). w = largeur."""
    k = w / 100
    pts = "M-50 30 L-50 -14 L-25 8 L0 -32 L25 8 L50 -14 L50 30 Z"
    boules = "".join(f'<circle cx="{x}" cy="{y}" r="6.5"/>' for x, y in ((-50, -14), (0, -32), (50, -14)))
    gemmes = "".join(f'<circle cx="{x}" cy="22" r="3.6" fill="{CH}" stroke="none"/>' for x in (-30, 0, 30))
    return (f'<g transform="translate({cx:.0f} {cy:.0f}) rotate({rot}) scale({k:.3f})" fill="url(#Cuivre2027)" stroke="{CH}" '
            f'stroke-width="3.2" stroke-linejoin="round"><path d="{pts}"/>{boules}'
            f'<path d="M-50 14 H50" fill="none" stroke-width="2.4"/>{gemmes}</g>')

def couronne_reelle(cx, cy, rx, h, n=12, nom="COURONNE"):
    """Couronne dorée en volume, posée sur une galette : (cx, cy) = centre de l'ellipse de base, rx = demi-largeur,
    h = hauteur des pointes. L'arrière (intérieur, plus sombre) passe derrière, l'avant devant ; on voit la galette au milieu."""
    import math
    ry = rx * 0.36
    def bande(t0, t1, pas=120):
        bas, haut = [], []
        for i in range(pas + 1):
            t = t0 + (t1 - t0) * i / pas
            u = (t - math.pi / 2) * n / (2 * math.pi)
            dent = 1 - 2 * abs(u - round(u))
            x, y = cx + rx * math.cos(t), cy + ry * math.sin(t)
            bas.append((x, y)); haut.append((x, y - h * (0.40 + 0.60 * dent)))
        return bas, haut
    def trace(bas, haut):
        return "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in bas + haut[::-1]) + " Z"
    ba, ha = bande(math.pi, 2 * math.pi)
    bf, hf = bande(0, math.pi)
    lisere = lambda k: "M" + " L".join(f"{x:.0f} {y - h * k:.0f}" for x, y in bf)
    perles = ""
    for j in range(n // 2 + 1):
        t = math.pi / 2 + (j - n // 4) * 2 * math.pi / n
        if 0.05 < t < math.pi - 0.05:
            perles += f'<circle cx="{cx + rx * math.cos(t):.0f}" cy="{cy + ry * math.sin(t) - h * 0.215:.0f}" r="{h * 0.045:.0f}"/>'
    return (f'<defs><linearGradient id="{nom}_OR" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8A5318"/>'
            f'<stop offset="0.18" stop-color="#E9B95E"/><stop offset="0.36" stop-color="#FCE9B0"/><stop offset="0.55" stop-color="#D99C43"/>'
            f'<stop offset="0.78" stop-color="#F6D488"/><stop offset="1" stop-color="#8A5318"/></linearGradient>'
            f'<linearGradient id="{nom}_DOS" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6B3F14"/>'
            f'<stop offset="0.5" stop-color="#B57A2E"/><stop offset="1" stop-color="#6B3F14"/></linearGradient>'
            f'<radialGradient id="{nom}_OMBRE"><stop offset="0.55" stop-color="#1E0D04" stop-opacity="0.55"/><stop offset="1" stop-color="#1E0D04" stop-opacity="0"/></radialGradient></defs>'
            f'<g id="{nom}" stroke-linejoin="round"><ellipse cx="{cx:.0f}" cy="{cy + ry * 0.25:.0f}" rx="{rx * 1.16:.0f}" ry="{ry * 1.35:.0f}" fill="url(#{nom}_OMBRE)"/>'
            f'<path d="{trace(ba, ha)}" fill="url(#{nom}_DOS)" stroke="#5A3410" stroke-width="{h * 0.02:.1f}"/>'
            f'<path d="{trace(bf, hf)}" fill="url(#{nom}_OR)" stroke="#6B3F14" stroke-width="{h * 0.025:.1f}"/>'
            f'<path d="{lisere(0.10)}" fill="none" stroke="#8A5318" stroke-width="{h * 0.022:.1f}"/>'
            f'<path d="{lisere(0.33)}" fill="none" stroke="#8A5318" stroke-width="{h * 0.022:.1f}"/>'
            f'<g fill="#B3261E" stroke="#6B1510" stroke-width="{h * 0.012:.1f}">{perles}</g></g>')

def badge5(x, y, w, sombre=True):
    """Sticker fidélité, formulation validée par Noah (déc. 2026) : « Cagnottez 5 % sur votre carte de fidélité ».
    Tout en Impact (police exacte dans Illustrator). sombre=True : pastille chocolat (sur fond chocolat ou crème)."""
    h = w * 0.34
    fond_, trait, txt = ("#3A2213", CR, CR) if sombre else (CR, CH, CH)
    s1, s2 = h * 0.30, h * 0.50
    l1, l2, esp = larg("CAGNOTTEZ", s1), larg("5%", s2), h * 0.10
    x0 = x + (w - l1 - esp - l2) / 2
    yb = y + h * 0.50
    bx, bw, by, bh = x + w * 0.08, w * 0.84, y + h * 0.60, h * 0.28
    s3 = min(h * 0.20, impact_ajuste("SUR VOTRE CARTE DE FIDÉLITÉ", bw * 0.88))
    return (f'<g id="badge-fidelite"><rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{h / 2:.0f}" fill="{fond_}" '
            f'stroke="{trait}" stroke-width="{h * 0.03:.0f}"/>'
            + text(x0, yb, "CAGNOTTEZ", s1, txt, anchor="start") + text(x0 + l1 + esp, yb, "5%", s2, CJ if sombre else CH, anchor="start")
            + f'<rect x="{bx:.0f}" y="{by:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="{bh * 0.3:.0f}" fill="url(#Cuivre2027)"/>'
            + text(x + w / 2, by + bh / 2 + s3 * 0.38, "SUR VOTRE CARTE DE FIDÉLITÉ", s3, "#3A2213") + '</g>')

def prix(cx, cy, etiquette, montant, x_etiq):
    return (text(x_etiq, cy + 22, etiquette, 62, CJ, anchor="start")
            + ovale_prix(cx, cy, 190, 108, montant, size=70, rot=-4))

def galette_cidre():
    courbe = f"M0 800 C 330 930, 820 640, {W} 760 V{H} H0 Z"
    titre = "CIDRE OFFERT !"
    corps = impact_ajuste(titre, W - 200)
    b = [fond(courbe),
         '<g id="PHOTOS" clip-path="url(#CLIP_PAGE)">', ombre(620, 1680, 680, 100), ombre(1235, 1700, 190, 40),
         image(IMG / "galette-losanges-1.png", -40, 850, 1300, 860, 1250, id="galette"),
         image(IMG / "cidre-val-de-rance.png", 1090, 655, 290, 1060, 1000, id="cidre"),
         couronne(330, 1010, 330, -14), feve(3, 640, 1020, 230, 3), feve(6, 870, 1110, 245, 5),
         feve(5, 150, 1720, 250, -5), feve(8, 1010, 1730, 255, 4), feve(1, 760, 1745, 240, -2),
         '</g><g id="TEXTES">',
         slab(W / 2, 200, "Pour l'Épiphanie, chez Galzin…", 92, CH),
         text(W / 2, 250 + corps * 0.82, titre, corps, CH),
         slab(W / 2, 250 + corps * 0.82 + 105, "pour l'achat d'une galette frangipane", 60, CH),
         slab(W / 2, 250 + corps * 0.82 + 180, "8 personnes ou 10 à 12 personnes", 60, CH),
         '</g><g id="PRIX">', prix(455, 1850, "8 PERS.", "19,90€", 45), prix(1245, 1850, "10-12 PERS.", "25,90€", 700), '</g>',
         f'<g id="LOGO_MENTIONS">{logo(55, 610, 250)}',
         text(W / 2, 2035, ALCOOL, 29, CR, HEROICA), text(W / 2, 2078, "Photos non contractuelles", 23, CR, HEROICA, italic=True), '</g>']
    return "\n".join(b)

def entete(accroche, titre, details, y=200, marge=100):
    """Les trois niveaux de texte du haut : accroche italique, titre Impact pleine largeur, détail italique."""
    corps = min(impact_ajuste(titre, W - 2 * marge), 300)
    yt = y + 50 + corps * 0.82
    out = [slab(W / 2, y, accroche, min(88, (W - 2 * marge) / (0.52 * E * len(accroche))), CH), text(W / 2, yt, titre, corps, CH)]
    out += [slab(W / 2, yt + 100 + i * 72, d, 58, CH) for i, d in enumerate(details)]
    return "".join(out)

def pied(alcool=False):
    return ((text(W / 2, 2035, ALCOOL, 29, CR, HEROICA) if alcool else "")
            + text(W / 2, 2078, "Photos non contractuelles", 23, CR, HEROICA, italic=True))

def eclat(cx, cy, r, n=12, rot=0):
    import math
    pts = []
    for i in range(n * 2):
        a = math.radians(rot + i * 180 / n)
        rr = r * (1 + 0.12 * ((i * 5) % 3 - 1)) if i % 2 == 0 else r * 0.62
        pts.append(f"{cx + rr * math.cos(a):.0f},{cy + rr * math.sin(a):.0f}")
    return f'<polygon points="{" ".join(pts)}" fill="url(#Cuivre2027)" stroke="{CH}" stroke-width="10" stroke-linejoin="round"/>'

def feves_collection():
    """Les fèves en vedette : la galette aux fèves en héros, puis les dix fèves alignées sur une pastille crème."""
    courbe = f"M0 760 C 380 900, 900 620, {W} 780 V{H} H0 Z"
    b = [fond(courbe), '<g id="PHOTOS" clip-path="url(#CLIP_PAGE)">', ombre(740, 1560, 560, 70),
         image(IMG / "galette-feves-minions.png", 190, 650, 1100, 930, 1100, id="galette-feves"), '</g>',
         f'<g id="PASTILLE"><rect x="60" y="1610" width="{W - 120}" height="390" rx="90" fill="{CR}"/></g>',
         '<g id="FEVES">' + "".join(feve(n, 135 + i * 134.5, 1968, 185 if i % 2 else 200) for i, n in enumerate([1, 5, 3, 9, 6, 2, 8, 4, 10, 7])) + '</g>',
         '<g id="TEXTES">', entete("Cette année, dans nos galettes…", "LES FÈVES MINIONS", ["De nombreuses fèves à collectionner !", "Galettes frangipane, pommes ou Nutella"]),
         text(W / 2, 1705, "LAQUELLE SERA DANS VOTRE PART ?", 62, CH, spacing=2), '</g>',
         f'<g id="LOGO_MENTIONS">{logo(60, 640, 230)}{pied()}</g>']
    return "\n".join(b)

def tarifs():
    """La carte des galettes : une galette en héros qui sort du cadre, la liste des prix sur le chocolat."""
    courbe = f"M0 640 C 420 560, 900 820, {W} 700 V{H} H0 Z"
    lignes = [("FRANGIPANE", None), ("Individuelle", "3,80€"), ("20 cm", "17,90€"), ("24 cm", "19,90€"), ("28 cm", "25,90€"),
              ("POMMES", None), ("20 cm", "17,90€"), ("NUTELLA", None), ("20 cm", "17,90€"), ("ROYAUME", None), ("400 g", "19,90€")]
    b = [fond(courbe), '<g id="PHOTOS" clip-path="url(#CLIP_PAGE)">', ombre(1150, 1260, 480, 70),
         image(IMG / "galette-feuille-1.png", 760, 600, 900, 660, 1100, id="galette"),
         feve(9, 1010, 1340, 215, -4), feve(6, 1200, 1390, 235, 4), feve(3, 1380, 1345, 210, -3), '</g>', '<g id="TEXTES">',
         entete("Pour l'Épiphanie, chez Galzin", "NOS GALETTES DES ROIS", ["Faites maison, 100 % pur beurre"], y=180)]
    y = 900
    for nom, px in lignes:
        if px is None:
            y += 38
            b.append(text(90, y, nom, 78, CJ, anchor="start", spacing=2)); y += 78
        else:
            b.append(slab(110, y, nom, 60, CR, "start"))
            b.append(f'<line x1="430" y1="{y - 14}" x2="560" y2="{y - 14}" stroke="{CR}" stroke-width="5" stroke-dasharray="4 16" stroke-linecap="round"/>')
            b.append(slab(820, y, px, 68, CJ, "end")); y += 80
    b += ['</g>', '<g id="PICTOS">' + eclat(1160, 1720, 270, rot=-10) + '</g>',
          f'<g transform="rotate(-10 1160 1720)">' + text(1160, 1690, "FÈVES", 80, CH) + text(1160, 1762, "LES MINIONS", 54, CH)
          + slab(1160, 1814, "à collectionner", 34, CH) + '</g>',
          f'<g id="LOGO_MENTIONS">{pied()}</g>']
    return "\n".join(b)

def deux_galettes():
    """L'offre 2 galettes 20 cm : deux galettes en héros qui se chevauchent, éclat « LES 2 » et prix."""
    courbe = f"M0 790 C 330 660, 860 930, {W} 760 V{H} H0 Z"
    b = [fond(courbe), '<g id="PHOTOS" clip-path="url(#CLIP_PAGE)">', ombre(740, 1740, 720, 100),
         image(IMG / "galette-feuille-2.png", 560, 820, 1060, 790, 1150, id="galette-2"),
         image(IMG / "galette-losanges-2.png", -70, 1010, 1080, 810, 1150, id="galette-1"),
         feve(5, 1180, 1790, 250, 4), feve(8, 560, 1150, 235, -4), feve(1, 1090, 900, 225, 3), '</g>',
         '<g id="TEXTES">', entete("Plus on est de fous…", "2 GALETTES", ["Les deux galettes de 20 cm", "Frangipane, pommes ou Nutella"], y=190),
         '</g>', '<g id="PICTOS">' + eclat(215, 960, 175, rot=-8) + '</g>',
         f'<g transform="rotate(-8 215 960)">' + text(215, 995, "LES 2", 110, CH) + '</g>',
         '<g id="PRIX">' + ovale_prix(1080, 1840, 330, 150, "33€", size=139, rot=-5)
         + slab(430, 1880, "au lieu de 35,80€", 62, CR) + '</g>',
         f'<g id="LOGO_MENTIONS">{pied()}</g>']
    return "\n".join(b)

def royaume_cidre():
    """À l'achat d'un royaume, une bouteille de cidre offerte : la bouteille en grand au premier plan, devant le royaume.
    Pas de fèves Minions ici : elles ne sont que dans les galettes."""
    courbe = f"M0 800 C 330 930, 820 640, {W} 760 V{H} H0 Z"
    titre = "CIDRE OFFERT !"
    corps = impact_ajuste(titre, W - 200)
    yt = 250 + corps * 0.82
    b = [fond(courbe),
         '<g id="PHOTOS" clip-path="url(#CLIP_PAGE)">', ombre(560, 1640, 640, 90),
         image(IMG / "royaume.png", -90, 900, 1240, 800, 1400, id="royaume"), ombre(1215, 1965, 230, 45, 0.6),
         image(IMG / "cidre-val-de-rance.png", 1040, 625, 350, 1360, 1000, id="cidre"), '</g>',
         '<g id="PICTOS">' + eclat(900, 900, 200, rot=-8) + '</g>',
         '<g transform="rotate(-8 900 900)">' + text(900, 895, "OFFERTE", 62, CH) + slab(900, 945, "la bouteille", 34, CH) + '</g>',
         '<g id="TEXTES">', slab(W / 2, 200, "Pour l'Épiphanie, chez Galzin…", 92, CH),
         text(W / 2, yt, titre, corps, CH),
         slab(W / 2, yt + 105, "pour l'achat d'un royaume", 66, CH),
         slab(640, yt + 180, "Brioche des rois aux fruits confits, 400 g", 50, CH),
         '</g><g id="PRIX">', ovale_prix(760, 1855, 285, 130, "19,90€", size=97, rot=-5),
         slab(80, 1835, "Le royaume", 52, CR, "start"), slab(80, 1900, "+ le cidre offert", 52, CR, "start"), '</g>',
         f'<g id="LOGO_MENTIONS">{logo(55, 610, 250)}{pied(alcool=True)}</g>']
    return "\n".join(b)

if __name__ == "__main__":
    # Les quatre autres affichettes sont dans build_creatif.py (compositions variées).
    for nom, f in (("galette-cidre-offert", galette_cidre),):
        p = HERE / f"galzin-epiphanie-{nom}-A5.svg"
        p.write_text(svg(W, H, f(), f"Galzin - Epiphanie 2027 - {nom} A5"), encoding="utf-8"); print(p.name)

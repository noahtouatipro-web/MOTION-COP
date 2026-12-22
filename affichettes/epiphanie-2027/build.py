"""Épiphanie 2027 — affichettes A5 Galzin × fèves Les Minions. Usage : python3 build.py
Prix : affichettes/_kit-galzin/NOUVEAUX_TARIFS_2026.xlsx (D240 + cidre 19,90 € ; D280 + cidre 25,90 € ; royaume 400 g + cidre 19,90 €)."""
import sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "../../.claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, HEROICA, svg, text, image, logo, ovale_prix, motif

CH, CR, CJ = C["chocolat_2027"], C["creme_2027"], C["creme_jaune_2027"]
W, H = 1480, 2100
IMG = HERE / "images"
ALCOOL = "L'abus d'alcool est dangereux pour la santé, à consommer avec modération."

def slab(x, y, t, s, fill, anchor="middle"):
    return text(x, y, t, s, fill, HEROICA, anchor=anchor, italic=True, bold=True)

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

def prix(cx, cy, etiquette, montant, x_etiq):
    return (text(x_etiq, cy + 34, etiquette, 96, CJ, anchor="start")
            + ovale_prix(cx, cy, 205, 112, montant, size=92, rot=-4))

def galette_cidre():
    courbe = f"M0 800 C 330 930, 820 640, {W} 760 V{H} H0 Z"
    titre = "CIDRE OFFERT !"
    corps = impact_ajuste(titre, W - 200)
    b = [fond(courbe),
         '<g id="PHOTOS" clip-path="url(#CLIP_PAGE)">', ombre(620, 1680, 680, 100), ombre(1235, 1700, 190, 40),
         image(IMG / "galette-losanges-1.png", -40, 850, 1300, 860, 1250, id="galette"),
         image(IMG / "cidre-val-de-rance.png", 1085, 600, 300, 1110, 1000, id="cidre"),
         feve(9, 400, 1100, 255, -4), feve(3, 640, 1020, 230, 3), feve(6, 870, 1110, 245, 5),
         feve(5, 150, 1720, 250, -5), feve(8, 1010, 1730, 255, 4), feve(1, 760, 1745, 240, -2),
         '</g><g id="TEXTES">',
         slab(W / 2, 200, "Pour l'Épiphanie, chez Galzin…", 92, CH),
         text(W / 2, 250 + corps * 0.82, titre, corps, CH),
         slab(W / 2, 250 + corps * 0.82 + 105, "pour l'achat d'une galette frangipane", 60, CH),
         slab(W / 2, 250 + corps * 0.82 + 180, "24 cm ou 28 cm", 60, CH),
         '</g><g id="PRIX">', prix(505, 1850, "24 CM", "19,90€", 60), prix(1235, 1850, "28 CM", "25,90€", 790), '</g>',
         f'<g id="LOGO_MENTIONS">{logo(55, 610, 250)}',
         text(W / 2, 2035, ALCOOL, 33, CR, HEROICA), text(W / 2, 2078, "Photos non contractuelles", 28, CR, HEROICA, italic=True), '</g>']
    return "\n".join(b)

if __name__ == "__main__":
    for nom, f in (("galette-cidre-offert", galette_cidre),):
        p = HERE / f"galzin-epiphanie-{nom}-A5.svg"
        p.write_text(svg(W, H, f(), f"Galzin - Epiphanie 2027 - {nom} A5"), encoding="utf-8"); print(p.name)

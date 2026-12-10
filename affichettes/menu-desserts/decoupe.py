"""Découpe les photos de l'ancienne page (source/ancienne-page-desserts.jpg) :
la photo du muffin (en-tête) et les 18 vignettes produits, détourées sur fond transparent.

Usage : python3 decoupe.py  ->  images/*.png, images/photo-muffin.jpg
Les photos sortent à la définition de l'ancienne page (≈170 dpi en A4) : à remplacer par
les photos d'origine si elles existent.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).parent
SRC = Image.open(HERE / "source/ancienne-page-desserts.jpg").convert("RGB")

# (nom de fichier, cadre x0 y0 x1 y1 dans l'ancienne page 1414 x 2000)
VIGNETTES = [
    ("tartelette-pommes", (59, 827, 164, 908)), ("tartelette-nounours", (62, 924, 155, 1005)),
    ("tartelette-citron", (48, 1010, 154, 1103)), ("tartelette-poire", (55, 1115, 163, 1200)),
    ("tartelette-abricots", (56, 1216, 166, 1290)), ("eclair-chocolat", (64, 1308, 160, 1399)),
    ("eclair-cafe", (65, 1407, 159, 1495)), ("framboisier", (63, 1500, 157, 1592)),
    ("millefeuille", (64, 1617, 165, 1681)),
    ("tartelette-fraises", (745, 845, 841, 921)), ("macaron-framboise", (732, 936, 839, 1011)),
    ("part-de-flaune", (743, 1030, 838, 1101)), ("royal", (739, 1124, 840, 1195)),
    ("russe", (738, 1213, 839, 1288)), ("flan", (739, 1312, 838, 1377)),
    ("browkies", (730, 1386, 837, 1486)), ("muffin-chocolat", (744, 1493, 832, 1585)),
    ("salade-de-fruits", (739, 1594, 840, 1668)),
]
PAD, ZOOM = 2, 3


def detoure(im):
    """Rend transparent le blanc relié aux bords (le blanc à l'intérieur du produit est gardé)."""
    w, h = im.size
    gris = im.convert("L").point(lambda v: 255 if v > 236 else 0)
    fond = gris.copy()
    for x in range(w):
        for y in (0, h - 1):
            if fond.getpixel((x, y)) == 255:
                ImageDraw.floodfill(fond, (x, y), 128)
    for y in range(h):
        for x in (0, w - 1):
            if fond.getpixel((x, y)) == 255:
                ImageDraw.floodfill(fond, (x, y), 128)
    alpha = fond.point(lambda v: 0 if v == 128 else 255)
    im = im.resize((w * ZOOM, h * ZOOM), Image.LANCZOS)
    alpha = alpha.resize((w * ZOOM, h * ZOOM), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
    im.putalpha(alpha)
    return im


if __name__ == "__main__":
    out = HERE / "images"
    for nom, (x0, y0, x1, y1) in VIGNETTES:
        detoure(SRC.crop((x0 - PAD, y0 - PAD, x1 + PAD, y1 + PAD))).save(out / f"{nom}.png", optimize=True)
    # photo d'en-tête : le cadre arrondi est refait en vectoriel (masque) dans build.py
    muffin = SRC.crop((0, 0, 700, 640))
    muffin.resize((1400, 1280), Image.LANCZOS).save(out / "photo-muffin.jpg", quality=92)
    print(len(VIGNETTES), "vignettes + photo-muffin.jpg")

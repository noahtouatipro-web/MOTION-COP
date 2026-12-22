"""Détoure les photos produits du site (fond blanc) et les agrandit ×3.

Usage : python3 detourer.py   (lit assets/sources/*.jpg, écrit assets/img/*.png)
"""
import glob
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ICI = os.path.dirname(os.path.abspath(__file__))
ECHELLE = 3
SEUIL = 246  # au-dessus : fond blanc (s'il touche le bord)


def detourer(chemin, sortie):
    src = Image.open(chemin).convert("RGB")
    grand = src.resize((src.width * ECHELLE, src.height * ECHELLE), Image.LANCZOS)
    grand = grand.filter(ImageFilter.UnsharpMask(radius=2.2, percent=85, threshold=2))

    # Fond = blanc relié au bord de l'image (les blancs à l'intérieur du produit sont gardés).
    clair = np.asarray(grand).min(axis=2) >= SEUIL
    masque = Image.fromarray(np.where(clair, 255, 0).astype("uint8")).copy()
    w, h = masque.size
    for x, y in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (w // 2, h - 1), (0, h // 2), (w - 1, h // 2)]:
        if masque.getpixel((x, y)) == 255:
            ImageDraw.floodfill(masque, (x, y), 128)
    fond = np.asarray(masque) == 128

    alpha = Image.fromarray(np.where(fond, 0, 255).astype("uint8"))
    alpha = alpha.filter(ImageFilter.MinFilter(5))  # rogne le liseré blanc
    alpha = alpha.filter(ImageFilter.GaussianBlur(1.6))
    a = np.asarray(alpha).astype("float32") / 255.0

    # Retire le blanc du fond mélangé dans les pixels de bord.
    rgb = np.asarray(grand).astype("float32")
    aa = np.clip(a, 0.05, 1)[..., None]
    rgb = np.clip((rgb - (1 - aa) * 255.0) / aa, 0, 255)
    rgb = np.where(a[..., None] > 0.98, np.asarray(grand).astype("float32"), rgb)

    out = Image.fromarray(np.dstack([rgb, a * 255]).astype("uint8"), "RGBA")
    boite = out.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    marge = 12
    boite = (max(boite[0] - marge, 0), max(boite[1] - marge, 0), min(boite[2] + marge, w), min(boite[3] + marge, h))
    out = out.crop(boite)
    out.save(sortie, optimize=True)
    return out.size


if __name__ == "__main__":
    os.makedirs(os.path.join(ICI, "img"), exist_ok=True)
    for f in sorted(glob.glob(os.path.join(ICI, "sources", "*.jpg"))):
        nom = os.path.splitext(os.path.basename(f))[0]
        print(nom, detourer(f, os.path.join(ICI, "img", nom + ".png")))

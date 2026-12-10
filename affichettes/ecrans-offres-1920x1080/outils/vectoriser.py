"""Vectorise les titres décoratifs des panneaux d'origine (polices manuscrites / fantaisie inconnues)
en tracés SVG, enregistrés dans traces.json. À relancer seulement si on change les zones.
Usage : python3 outils/vectoriser.py   (nécessite : pip install potracer pillow numpy)"""
import json, os, sys, numpy as np
from PIL import Image
import potrace

ICI = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(ICI, "..", "reference")
PANNEAUX = {1: "original-1-cafe.jpg", 2: "original-2-croissant-chocolatine-par-4.jpg",
            3: "original-3-prix-garantis-patisserie.jpg", 4: "original-4-prix-garantis-traiteur.jpg",
            5: "original-5-prix-garantis-viennoiseries.jpg", 6: "original-6-lot-8-viennoiseries.jpg"}

CREME, BRUN, NOIR, BLANC = (255, 247, 236), (178, 124, 86), (30, 25, 28), (255, 255, 255)
JAUNE, OR, BEIGE = (255, 233, 194), (238, 214, 168), (244, 220, 174)

# nom : (panneau, zone x0 y0 x1 y1, couleur texte, couleur fond, seuil, zones exclues)
ZONES = {
    "p1_grains":       (1, (70, 125, 197, 255), NOIR, CREME, .5, []),
    "p1_cafe":         (1, (197, 90, 776, 430), NOIR, CREME, .5, []),
    "p1_sur_place":    (1, (45, 425, 940, 566), NOIR, CREME, .5, []),
    "p1_petit_dej":    (1, (1400, 60, 1850, 290), JAUNE, BRUN, .5, [(1330, 228, 1622, 370)]),
    "p1_croissant_ou_chocolatine": (1, (1140, 375, 1815, 632), BLANC, BRUN, .5, [(1205, 380, 1298, 470)]),
    "p2_croissant":    (2, (140, 55, 800, 236), NOIR, CREME, .6, []),
    "p2_chocolatine":  (2, (1055, 50, 1835, 236), BLANC, BRUN, .5, []),
    "fait_par_nous":   (2, (720, 925, 1272, 1079), NOIR, BEIGE, "neutre", [(1245, 925, 1272, 1000)]),
    "trois":           (3, (150, 430, 340, 622), NOIR, BLANC, .5, []),
    "p3_produit":      (3, (318, 455, 965, 578), NOIR, OR, .5, [(455, 556, 800, 640)]),
    "p4_produit":      (4, (318, 455, 965, 578), NOIR, OR, .5, [(455, 556, 800, 640)]),
    "p5_produit":      (5, (318, 455, 965, 578), NOIR, OR, .5, [(455, 556, 800, 640)]),
    "sur_selection":   (3, (281, 680, 827, 775), BLANC, BRUN, .5, []),
    "sur_tout":        (5, (281, 680, 827, 775), BLANC, BRUN, .5, []),
    "toujours_credites": (3, (385, 855, 850, 945), BLANC, (5, 0, 3), .5, []),
    "cinq_pour_cent":  (3, (150, 848, 352, 986), BLANC, (5, 0, 3), .5, [(328, 845, 352, 878), (338, 962, 352, 990)]),
    "carte_de_fidelite": (3, (413, 950, 812, 1010), NOIR, OR, .5, []),
    "p3_g":            (3, (990, 255, 1246, 555), (10, 5, 8), BRUN, .5, []),
    "p4_g":            (4, (990, 213, 1246, 513), (10, 5, 8), BRUN, .5, []),
    "p5_g":            (5, (990, 284, 1246, 584), (10, 5, 8), BRUN, .5, []),
    "p3_prix_arantis": (3, (1246, 270, 1885, 550), BLANC, BRUN, .5, []),
    "p4_prix_arantis": (4, (1246, 228, 1885, 508), BLANC, BRUN, .5, []),
    "p5_prix_arantis": (5, (1246, 299, 1885, 579), BLANC, BRUN, .5, []),
    "p3_titre":        (3, (990, 560, 1905, 1000), (10, 5, 8), BRUN, .5, []),
    "p4_titre":        (4, (990, 515, 1905, 1000), (10, 5, 8), BRUN, .5, []),
    "p5_titre":        (5, (990, 584, 1905, 1000), (10, 5, 8), BRUN, .5, []),
    "p6_4_croissants": (6, (40, 110, 960, 310), NOIR, CREME, .6, []),
    "p6_plus":         (6, (490, 395, 620, 520), NOIR, CREME, .6, []),
    "p6_4_chocolatines": (6, (30, 485, 1075, 683), NOIR, CREME, .6, []),
}

def vectoriser(img, zone, fg, bg, seuil, exclues, ech=4):
    x0, y0, x1, y1 = zone
    a = np.asarray(img.crop(zone).resize(((x1 - x0) * ech, (y1 - y0) * ech), Image.LANCZOS)).astype(np.float32)
    if seuil == "neutre":      # texte sombre et neutre (écarte les bruns des viennoiseries)
        m = (a.max(2) - a.min(2) < 34) & (a.mean(2) < 120)
    else:
        d = np.array(fg, np.float32) - np.array(bg, np.float32)
        m = ((a - np.array(bg, np.float32)) @ d) / float(d @ d) > seuil
    for (ex0, ey0, ex1, ey1) in exclues:
        m[max(0, (ey0 - y0) * ech):max(0, (ey1 - y0) * ech), max(0, (ex0 - x0) * ech):max(0, (ex1 - x0) * ech)] = False
    m[0, :] = m[-1, :] = False; m[:, 0] = m[:, -1] = False
    # potracer inverse le masque à la création du Bitmap : on lui passe donc le négatif
    courbes = potrace.Bitmap(~m).trace(turdsize=5 * ech * ech, alphamax=1.0, opttolerance=0.25)
    f = lambda p: f"{x0 + p.x / ech:.2f} {y0 + p.y / ech:.2f}"
    out = []
    for c in courbes:
        out.append("M" + f(c.start_point))
        for s in c.segments:
            out.append("L" + f(s.c) + "L" + f(s.end_point) if s.is_corner else "C" + f(s.c1) + " " + f(s.c2) + " " + f(s.end_point))
        out.append("Z")
    return "".join(out)

if __name__ == "__main__":
    seuls = sys.argv[1:]
    dest = os.path.join(ICI, "..", "traces.json")
    traces = json.load(open(dest)) if os.path.exists(dest) else {}
    imgs = {}
    for nom, (p, zone, fg, bg, seuil, exclues) in ZONES.items():
        if seuls and nom not in seuls: continue
        if p not in imgs: imgs[p] = Image.open(os.path.join(REF, PANNEAUX[p])).convert("RGB")
        traces[nom] = vectoriser(imgs[p], zone, fg, bg, seuil, exclues)
        print(nom, len(traces[nom]) // 1024, "ko")
    json.dump(traces, open(dest, "w"), indent=0)

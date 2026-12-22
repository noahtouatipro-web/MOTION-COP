"""Construit le fond nettoyé (étendu à droite) et les calques RGBA à partir des masques."""
import sys, json
import numpy as np, cv2
from scipy import ndimage as ndi

SRC, OUT, DEST = sys.argv[1], sys.argv[2], sys.argv[3]
bgr = cv2.imread(SRC); H, W = bgr.shape[:2]
M = np.load(OUT + "/masques.npz"); LIGNES = json.load(open(OUT + "/lignes.json"))
EXT = 260  # prolongement du fond vers la droite (px source)

def dil(m, r): return cv2.dilate(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1, 2*r+1))) > 0
def ero(m, r): return cv2.erode(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1, 2*r+1))) > 0
def flou(m, s): return cv2.GaussianBlur(m.astype(np.float32), (0, 0), s)

txt = np.zeros((H, W), bool)
for k in LIGNES: txt |= M[k]
txt_l = dil(txt, 9)
pomp = M["pomp"]; boul = M["boul"]; tag = M["tag"]; env = M["env"]
pomp_l = dil(pomp, 5) | M["pomp_ombre"]; boul_l = dil(boul, 5) | M["boul_ombre"]; tag_l = dil(tag, 3); tag_trou = dil(tag, 16)

# --- fond nettoyé -----------------------------------------------------------------------------
trou = dil(txt_l | pomp_l | boul_l | tag_trou | env, 6)
trou[1195:] = False
t = cv2.inpaint(bgr, trou.astype(np.uint8) * 255, 7, cv2.INPAINT_TELEA)
d = ndi.distance_transform_edt(trou)
lisse = cv2.GaussianBlur(t, (0, 0), 28)
k = np.clip(d / 45.0, 0, 1)[..., None]
fond = (t * (1 - k) + lisse * k)
# léger grain pour éviter l'aplat trop lisse dans les grands trous
rng = np.random.default_rng(7)
fond = np.clip(fond + (rng.normal(0, 1.2, (H, W, 1)) * (k > 0)), 0, 255).astype(np.uint8)
col = fond[:, W - 2:W - 1]
fond_e = np.concatenate([fond, np.repeat(col, EXT, axis=1)], axis=1)
cv2.imwrite(DEST + "/odp-fond.png", fond_e)

# --- calques ------------------------------------------------------------------------------------
boites = {}
def calque(nom, rgb_bgr, alpha, marge=6):
    ys, xs = np.where(alpha > 0.01)
    x0, x1, y0, y1 = max(xs.min() - marge, 0), min(xs.max() + marge + 1, W), max(ys.min() - marge, 0), min(ys.max() + marge + 1, H)
    a = (np.clip(alpha[y0:y1, x0:x1], 0, 1) * 255).astype(np.uint8)
    cv2.imwrite(f"{DEST}/odp-{nom}.png", np.dstack([rgb_bgr[y0:y1, x0:x1], a]))
    boites[nom] = [int(x0), int(y0), int(x1 - x0), int(y1 - y0)]

def doux(m, s=1.6): return np.clip(flou(m, s) * 1.15 - 0.075, 0, 1)

# couronne : on reconstruit ce qui passe derrière le pompier / la boulangère / les textes
cache = dil(pomp | boul | txt_l, 4) & dil(env, 4)
cour = cv2.inpaint(bgr, cache.astype(np.uint8) * 255, 6, cv2.INPAINT_TELEA)
calque("couronne", cour, doux(env, 7))
calque("pompier", bgr, np.maximum(doux(dil(pomp, 4)), flou(M["pomp_ombre"], 5)))
calque("boulangere", bgr, np.maximum(doux(dil(boul, 4)), flou(M["boul_ombre"], 5)))
calque("etiquette", bgr, np.maximum(doux(tag_l), flou(dil(M["tag"], 8), 5) * 0.9))
for kname in LIGNES:
    calque(kname, bgr, doux(dil(M[kname], 9)))

# masque serré de la couronne (pour le reflet) : écart au fond nettoyé
ecart = np.abs(cour.astype(np.int32) - fond.astype(np.int32)).max(-1)
serre = (ecart > 26) & ero(env, 6)
serre = ndi.binary_fill_holes(cv2.morphologyEx(serre.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))) > 0)
lab, n = ndi.label(serre); sz = ndi.sum(serre, lab, range(1, n + 1)); serre = lab == (np.argmax(sz) + 1)
x0, y0, w, h = boites["couronne"]
a = (doux(serre, 1.5)[y0:y0 + h, x0:x0 + w] * 255).astype(np.uint8)
cv2.imwrite(DEST + "/odp-couronne-masque.png", np.dstack([np.full((h, w, 3), 255, np.uint8), a]))
json.dump({"ext": EXT, "boites": boites}, open(DEST + "/boites.json", "w"), indent=1)

# --- contrôle : recomposition au repos vs original ------------------------------------------------
comp = fond.astype(np.float32).copy()
for nom in ["couronne", "boulangere", "pompier", "etiquette"] + list(LIGNES):
    x0, y0, w, h = boites[nom]
    im = cv2.imread(f"{DEST}/odp-{nom}.png", cv2.IMREAD_UNCHANGED).astype(np.float32)
    al = im[..., 3:] / 255
    comp[y0:y0 + h, x0:x0 + w] = comp[y0:y0 + h, x0:x0 + w] * (1 - al) + im[..., :3] * al
err = np.abs(comp - bgr).max(-1)
print("écart recomposition : moyen %.2f, >12 : %.3f %%, max %d" % (err.mean(), (err > 12).mean() * 100, err.max()))
cv2.imwrite(OUT + "/recomp.jpg", comp.astype(np.uint8))
cv2.imwrite(OUT + "/fond.jpg", fond_e)
cv2.imwrite(OUT + "/serre.jpg", (serre * 255).astype(np.uint8))
print(boites)

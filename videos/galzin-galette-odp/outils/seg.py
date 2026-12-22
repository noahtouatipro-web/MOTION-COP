"""Découpe le visuel ODP (1400x1400) en calques : fond nettoyé + couronne, pompier, boulangère, étiquette, textes."""
import sys, json
import numpy as np, cv2
from scipy import ndimage as ndi

SRC, OUT = sys.argv[1], sys.argv[2]
bgr = cv2.imread(SRC); rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.int32)
H, W = rgb.shape[:2]
R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
lum = (0.299 * R + 0.587 * G + 0.114 * B)
mn = rgb.min(-1); mx = rgb.max(-1)
yy, xx = np.mgrid[0:H, 0:W]

def rect(x0, y0, x1, y1):
    m = np.zeros((H, W), bool); m[y0:y1, x0:x1] = True; return m
def dil(m, r): return cv2.dilate(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1, 2*r+1))) > 0
def ero(m, r): return cv2.erode(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1, 2*r+1))) > 0
def close(m, r): return ero(dil(m, r), r)
def opn(m, r): return dil(ero(m, r), r)
def fill(m): return ndi.binary_fill_holes(m)
def biggest(m, n=1):
    lab, k = ndi.label(m)
    if k == 0: return m
    sz = ndi.sum(m, lab, range(1, k + 1)); keep = np.argsort(sz)[::-1][:n] + 1
    return np.isin(lab, keep)
def ell(cx, cy, rx, ry): return ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1

blue = (B > R + 25) & (B > 110)
red = (R > 170) & (G < 95) & (B < 95)
white = mn > 205
dark = lum < 95

# --- textes ---------------------------------------------------------------------------------
LIGNES = {"l1": (440, 22, 1312, 140), "l2": (826, 136, 904, 172), "l3": (512, 166, 1202, 262),
          "l4": (422, 838, 1028, 932), "l5": (338, 926, 1132, 1040), "l6": (222, 1036, 1218, 1128)}
txt = {}
for k, (x0, y0, x1, y1) in LIGNES.items():
    m = (blue | red) & rect(x0, y0, x1, y1)
    m = opn(m, 1)
    txt[k] = m

# --- étiquette ------------------------------------------------------------------------------
tagr = ((R > 130) & (G < 125) & (B < 130) & (R > G + 60)) & rect(118, 0, 420, 305)
tag = fill(close(biggest(opn(tagr, 2)), 6))
tag = dil(tag, 9)                                    # liseré blanc
ficelle = dil(dark & rect(205, 0, 262, 62), 2)
tag = tag | ficelle

# --- pompier --------------------------------------------------------------------------------
roi = rect(12, 300, 335, 1066) & ~rect(0, 900, 34, 1066)
skin = (R > 200) & (G > 150) & (G < 215) & (B > 115) & (B < 190) & (R > B + 40)
grey = (mx - mn < 45) & (mn > 120)
stripe = (G > 212) & (R > 225) & (B > 75) & (B < 200)
seed = (dark | skin | (stripe & ((xx < 262) | rect(255, 596, 302, 696))) | (grey & rect(140, 515, 285, 675))) & roi
pomp = fill(close(opn(seed, 1), 6))
pomp = biggest(pomp, 1)
pomp_ombre = ell(160, 1046, 118, 16)

# --- boulangère -----------------------------------------------------------------------------
roi = rect(1072, 470, 1388, 1066) & ~rect(1348, 880, 1400, 1066)
roi &= ~(rect(1072, 470, 1136, 600)) & ~ell(1112, 650, 20, 20) & ~ell(1140, 667, 20, 20) & ~rect(1072, 600, 1100, 720)
hair = (R > 80) & (R < 190) & (G < 110) & (B < 110) & (R > G + 30)
skin2 = (R > 215) & (G > 160) & (G < 235) & (B > 130) & (B < 215) & (R > B + 25)
greyw = (mx - mn < 40) & (mn > 140)
bag = np.zeros((H, W), np.uint8); cv2.line(bag, (1104, 810), (1356, 702), 1, 66); bag = bag > 0
txt_all = np.zeros((H, W), bool)
for m_ in txt.values(): txt_all |= m_
seed = ((dark | hair | skin2 | greyw | blue | red) & roi & ~dil(txt_all, 12)) | bag
boul = fill(close(opn(seed, 1), 6))
boul = biggest(boul, 1)
boul_ombre = ell(1228, 1042, 82, 13)

# --- couronne : enveloppe à main levée ----------------------------------------------------------
poly = np.array([(250, 470), (330, 440), (385, 360), (520, 360), (500, 440), (560, 400), (600, 340), (683, 250), (770, 340),
                 (840, 330), (880, 400), (945, 335), (1000, 380), (1060, 400), (1140, 355), (1150, 480), (1150, 600),
                 (1160, 680), (1100, 720), (1060, 760), (900, 810), (700, 832), (520, 832), (440, 825), (340, 780),
                 (320, 700), (290, 600)], np.int32)
env = np.zeros((H, W), np.uint8); cv2.fillPoly(env, [poly], 1); env = dil(env > 0, 22)

np.savez_compressed(OUT + "/masques.npz", tag=tag, pomp=pomp, pomp_ombre=pomp_ombre, boul=boul, boul_ombre=boul_ombre,
                    env=env, **txt)
json.dump(LIGNES, open(OUT + "/lignes.json", "w"))

# --- contrôle visuel ---------------------------------------------------------------------------
dbg = (rgb * 0.45).astype(np.uint8)
def teinte(m, c):
    dbg[m] = (0.45 * rgb[m] + 0.55 * np.array(c)).astype(np.uint8)
teinte(env, (0, 255, 0)); teinte(pomp | pomp_ombre, (255, 0, 255)); teinte(boul | boul_ombre, (0, 255, 255)); teinte(tag, (255, 255, 255))
for m in txt.values(): teinte(dil(m, 8), (80, 80, 255))
cv2.imwrite(OUT + "/dbg.jpg", cv2.cvtColor(dbg, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])

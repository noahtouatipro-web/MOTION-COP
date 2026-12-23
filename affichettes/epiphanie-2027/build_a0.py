"""Galzin × Minions (visuel Épiphanie de Malissa) reconstruit en A0 (841 × 1189 mm). Usage : python3 build_a0.py
Fond, courbe, textes, logo Galzin et badge : vectoriel net. Logo Minions, personnage, galettes et fèves : repris de
l'image source 1081 px (seul fichier disponible), agrandis — à remplacer par les originaux HD dès qu'on les a."""
import base64, io, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "../../.claude/skills/galzin-da/scripts"))
from galzin_kit import HEROICA, IMPACT, svg, text, logo
from build import badge5, couronne_reelle

SRC = Image.open(HERE / "a0/source-galzin-x-minions-1081px.webp").convert("RGB")
A = np.asarray(SRC).astype(float)
PW, PH = SRC.size
HR = Image.open(HERE / "a0/source-agrandie-x4.jpg").convert("RGB")
W, H = 8410, 11890
K = W / PW
Y0 = H - PH * K                      # la galette est coupée par le bas : le supplément de hauteur va en haut
CHOC, CREME = (66, 41, 24), (255, 239, 224)
hexa = lambda c: "#%02X%02X%02X" % c
# courbe crème / chocolat relevée sur l'image (polynôme de degré 6, y en fonction de x, en pixels source)
COEF = [-2.1770298619497394e-16, 2.5560497257916247e-13, 6.108697486087018e-10, -1.420701924593784e-07,
        -0.001189442894553602, 0.8090920523392408, 423.28366215167097]
p = lambda x: float(np.polyval(COEF, x))
dp = lambda x: float(np.polyval(np.polyder(COEF), x))
X = lambda x: x * K
Y = lambda y: Y0 + y * K

def courbe(x0, x1, dy=0, pas=60, debut="M"):
    """Morceau de la courbe en Bézier cubiques (unités A0), décalé de dy pixels."""
    n = max(1, round((x1 - x0) / pas)); h = (x1 - x0) / n
    d = f"{debut}{X(x0):.0f} {Y(p(x0) + dy):.0f}"
    for i in range(n):
        a, b = x0 + i * h, x0 + (i + 1) * h
        d += (f" C{X(a + h/3):.0f} {Y(p(a) + dy + dp(a) * h/3):.0f} {X(b - h/3):.0f} {Y(p(b) + dy - dp(b) * h/3):.0f} "
              f"{X(b):.0f} {Y(p(b) + dy):.0f}")
    return d

def decoupe(box, fond, graines, zone_creme=False, efface=(), facteur=4):
    """Morceau de l'image source rendu transparent là où c'est le fond uni, puis agrandi."""
    x0, y0, x1, y1 = box
    a = A[y0:y1, x0:x1]
    dist = np.linalg.norm(a - np.array(fond), axis=2)
    lab, _ = ndimage.label(dist < 30)
    ids = {lab[gy - y0, gx - x0] for gx, gy in graines} - {0}
    fondm = np.isin(lab, list(ids))
    alpha = np.where(fondm, np.clip((dist - 4) / 26, 0, 1), 1.0)
    if zone_creme:   # tout ce qui est au-dessus de la courbe (texte courbe compris) est redessiné en vectoriel
        yy, xx = np.mgrid[y0:y1, x0:x1]
        bord = np.polyval(COEF, xx)
        alpha[yy < bord + 4] = 0
        alpha[(yy < bord + 18) & (dist < 70)] = 0          # liseré de compression le long de la courbe
        alpha[(yy < bord + 50) & (dist < 45)] = 0          # ombre floue sous la courbe (laisserait une bande)
        alpha[(xx < 5) | (xx > PW - 6)] = 0                 # colonnes de bord de l'image source (filet clair à gauche vu sur le PDF d'impression)
    for ex0, ey0, ex1, ey1 in efface:
        alpha[max(ey0 - y0, 0):ey1 - y0, max(ex0 - x0, 0):ex1 - x0] = 0
    # couleurs : source lissée (2/3) puis agrandie ×4 par super-résolution (a0/source-agrandie-x4.jpg),
    # sinon les contours en dents de scie de l'image 1081 px se voient énormément en A0
    rgb = HR.crop((x0 * 4, y0 * 4, x1 * 4, y1 * 4)).resize(((x1 - x0) * facteur, (y1 - y0) * facteur), Image.LANCZOS)
    alpha = ndimage.gaussian_filter(alpha, 0.7)
    al = Image.fromarray((alpha * 255).astype("uint8")).resize(rgb.size, Image.BICUBIC)
    rgb.putalpha(al)
    buf = io.BytesIO(); rgb.save(buf, "PNG", optimize=True)
    return (x0, y0, x1, y1), base64.b64encode(buf.getvalue()).decode()

def img(nom, bloc):
    (x0, y0, x1, y1), d = bloc
    return (f'<image id="{nom}" x="{X(x0):.0f}" y="{Y(y0):.0f}" width="{(x1 - x0) * K:.0f}" height="{(y1 - y0) * K:.0f}" '
            f'xlink:href="data:image/png;base64,{d}"/>')

def slab(xpx, ypx, t, spx, anchor="middle"):
    return text(X(xpx), Y(ypx), t, spx * K * 0.82, hexa(CHOC), HEROICA, anchor=anchor, italic=True, bold=True)

def build():
    minions = decoupe((258, 250, 1010, 395), CREME, [(262, 254), (1005, 390)])
    photos = decoupe((0, 430, PW, PH), CHOC, [(450, 720), (30, 1200), (1050, 1300), (470, 800)], zone_creme=True,
                     efface=[(70, 588, 440, 716)])
    choc = courbe(0, PW) + f" V{H} H0 Z"
    b = [f'<g id="FOND"><rect width="{W}" height="{H}" fill="{hexa(CREME)}"/><path d="{choc}" fill="{hexa(CHOC)}"/></g>',
         f'<g id="PHOTOS">{img("photos-galettes-feves-minion", photos)}{img("logo-minions", minions)}</g>',
         f'<g id="COURONNE_GALETTE" transform="translate(0 {Y0:.0f}) scale({K:.4f})">{couronne_reelle(315, 1165, 145, 118)}</g>',
         f'<defs><path id="LIGNE_TEXTE" d="{courbe(96, 1081, dy=-13)}"/></defs>',
         '<g id="TEXTES">',
         slab(530, 125, "Cette année pour l’épiphanie,", 54),
         slab(530, 185, "les Minions s’emparent de nos galettes !!", 54),
         slab(322, 428, "De nombreuses fèves à collectionner !", 40, "start"),
         f'<text font-family="{HEROICA}" font-style="italic" font-weight="bold" font-size="{36 * K * 0.82:.0f}" fill="{hexa(CHOC)}">'
         f'<textPath xlink:href="#LIGNE_TEXTE" startOffset="0">Galettes et royaumes réalisés par nos pâtissiers</textPath></text>',
         f'<g transform="rotate(-90 {X(22):.0f} {Y(810):.0f})">' + text(X(22), Y(810), "Photos non contractuelles", 15 * K * 0.82, hexa(CREME), HEROICA, anchor="start", italic=True) + '</g>',
         '</g>',
         f'<g id="LOGO_BADGE">{logo(X(52), Y(229), 198 * K)}<g transform="translate({X(78):.0f} {Y(596):.0f}) scale({K:.4f})">{badge5(0, 0, 340)}</g></g>']
    return svg(W, H, "\n".join(b), "Galzin x Minions - Epiphanie - A0")

if __name__ == "__main__":
    f = HERE / "galzin-x-minions-epiphanie-A0.svg"
    f.write_text(build(), encoding="utf-8"); print(f.name, round(f.stat().st_size / 1e6, 1), "Mo")

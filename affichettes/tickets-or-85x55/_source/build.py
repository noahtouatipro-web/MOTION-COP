"""Tickets d'or 85x55 : version hologramme carré 30x30 mm.
Part des SVG vectorisés d'origine (hologramme 40x17). pip install fonttools brotli"""
import re, pathlib
from fontTools.ttLib import TTFont
from fontTools.svgLib.path import parse_path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
S = pathlib.Path(__file__).parent; OUT = S.parent
F = S.parents[2] / '.claude/skills/galzin-da/assets/fonts-apercu'
ANTON, ZB, ZI = (TTFont(F / f) for f in ('anton-latin-400-normal.woff2',
    'zilla-slab-latin-700-normal.woff2', 'zilla-slab-latin-700-italic.woff2'))
HX, HY, H = 535, 220, 300          # hologramme : 53,5 / 22 mm, 30x30 mm
CX = 455                           # axe de la colonne « À gratter »

def txt(font, s, cx, base, fill, width=None, size=None):
    gs, cm, x, pens = font.getGlyphSet(), font.getBestCmap(), 0, []
    bp = BoundsPen(gs)
    for c in s:
        g = gs[cm[ord(c)]]; g.draw(TransformPen(bp, (1,0,0,1,x,0))); pens.append((g, x)); x += g.width
    x0, _, x1, _ = bp.bounds
    k = width/(x1-x0) if width else size/font['head'].unitsPerEm
    p = SVGPathPen(gs, ntos=lambda v: f'{v:.2f}'.rstrip('0').rstrip('.'))
    for g, gx in pens:
        g.draw(TransformPen(p, (k,0,0,-k, cx-k*(x0+x1)/2+k*gx, base)))
    return f'<path d="{p.getCommands()}" fill="{fill}"/>'

def shift(frag, dx, dy):
    """Applique une translation dans les coordonnées (aucun transform dans le SVG livré)."""
    def d(m):
        p = SVGPathPen(None, ntos=lambda v: f'{v:.2f}'.rstrip('0').rstrip('.'))
        parse_path(m[1], TransformPen(p, (1,0,0,1,dx,dy))); return f' d="{p.getCommands()}"'
    frag = re.sub(r' d="([^"]*)"', d, frag)
    frag = re.sub(r' (c?x)="([^"]*)"', lambda m: f' {m[1]}="{float(m[2])+dx:g}"', frag)
    return re.sub(r' (c?y)="([^"]*)"', lambda m: f' {m[1]}="{float(m[2])+dy:g}"', frag)

def recto(kind, hidden, colour, hw):
    s = (S / f'galzin-ticket-recto-{kind}-vectorise.svg').read_text()
    K = kind.upper()
    s = s.replace('width="405" height="590" fill="url(#Cuivre)"', 'width="375" height="590" fill="url(#Cuivre)"')
    a, b = s.index(f'<g id="TEXTES_{K}">') + len(f'<g id="TEXTES_{K}">'), s.index(f'<g id="LOGO_{K}">')
    old = s[a:b]
    items = re.findall(r'<g fill.*?</g>|<path [^>]*/>', old, re.S)
    titre, date, couronne, *or_ = items[:9]
    br = '#5C2E15'
    new = titre + shift(date, 0, -8) + shift(couronne, 4, -15)
    new += shift(''.join(or_), -18, 0)
    new += txt(ANTON, 'À', CX, 275, br, size=41) + txt(ANTON, 'GRATTER', CX, 322, br, width=122)
    new += (f'<path d="M418 354H470V341L496 364L470 387V374H418Z" fill="url(#OrangeRouge)"/>')
    new += txt(ZB, 'Gagné ?', CX, 440, br, size=34)
    new += txt(ZI, 'Rendez-vous', CX, 472, br, size=24) + txt(ZI, 'au dos', CX, 498, br, size=24)
    new += f'</g><g id="SOUS_GRATTAGE_{K}"><rect x="{HX+10}" y="{HY+10}" width="280" height="280" rx="10" fill="#FFFFFF"/>'
    font = ANTON; cap = font['OS/2'].sCapHeight or 0
    bp = BoundsPen(font.getGlyphSet()); font.getGlyphSet()['H'].draw(bp); caph = bp.bounds[3]
    # largeur -> hauteur de capitale, pour centrer le mot verticalement
    gs, cm = font.getGlyphSet(), font.getBestCmap(); w = sum(gs[cm[ord(c)]].width for c in hidden)
    new += txt(font, hidden, HX+H/2, HY+H/2 + caph*hw/w/2, colour, width=hw) + '</g>'
    s = s[:a] + new + s[b:]
    s = s.replace('x="62" y="50" width="112"', 'x="46" y="30" width="112"')
    return s

files = {'1-recto-gagnant/galzin-ticket-recto-gagnant-vectorise': recto('gagnant', 'GAGNÉ !', '#E30F20', 240),
         '2-recto-perdant/galzin-ticket-recto-perdant-vectorise': recto('perdant', 'PERDU', '#5C2E15', 220),
         '3-verso/galzin-ticket-verso-vectorise': (S/'galzin-ticket-verso-vectorise.svg').read_text()
             .replace('x="728" y="50" width="100"', 'x="728" y="32" width="100"')}
for n, s in files.items():
    p = OUT / (n + '.svg'); p.parent.mkdir(exist_ok=True); p.write_text(s)
# Repère de pose de l'hologramme (à ne pas imprimer)
g = files['1-recto-gagnant/galzin-ticket-recto-gagnant-vectorise']
i = g.index('<g id="SOUS_GRATTAGE'); j = g.index('<g id="LOGO')
lab = lambda t, y, z: txt(ZB, t, HX+H/2, y, '#3B1F0E', size=z)
g = g[:i] + (f'<g id="HOLOGRAMME"><rect x="{HX}" y="{HY}" width="{H}" height="{H}" fill="#C9CCD1" stroke="#E30F20" stroke-width="3"/>'
    + lab('HOLOGRAMME', 350, 32) + lab('30 x 30 mm', 390, 32) + '</g>') + g[j:]
g = g.replace('</svg>', '<rect x="20" y="20" width="850" height="550" fill="none" stroke="#E30F20" stroke-width="2" stroke-dasharray="10 6"/></svg>')
(OUT/'repere-hologramme-NE-PAS-IMPRIMER.svg').write_text(g)

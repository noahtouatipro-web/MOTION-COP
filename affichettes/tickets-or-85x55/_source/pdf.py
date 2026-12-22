"""SVG -> PDF (cairo). Format exact 89x59, TrimBox 85x55, et PDF global 3 pages. pip install pypdf cairosvg"""
import pathlib, cairosvg
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject as R
O = pathlib.Path(__file__).parents[1]; m = 72/25.4
tout = PdfWriter()
for f in sorted(O.glob('[123]-*/*.svg')) + [O/'repere-hologramme-NE-PAS-IMPRIMER.svg']:
    f = f.with_suffix('.pdf'); cairosvg.svg2pdf(url=str(f.with_suffix('.svg')), write_to=str(f))
    w = PdfWriter(clone_from=PdfReader(f)); p = w.pages[0]
    assert abs(float(p.mediabox.width) - 89*m) < .01 and abs(float(p.mediabox.height) - 59*m) < .01
    p.mediabox = p.cropbox = p.bleedbox = R([0, 0, 89*m, 59*m])
    p.trimbox = p.artbox = R([2*m, 2*m, 87*m, 57*m])
    w.write(f)
    if 'vectorise' in f.name: tout.add_page(p)
(O/'4-GLOBAL').mkdir(exist_ok=True); tout.write(O/'4-GLOBAL/galzin-ticket-Tout.pdf')

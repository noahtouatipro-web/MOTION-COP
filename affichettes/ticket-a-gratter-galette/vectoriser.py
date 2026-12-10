"""Vectorise les textes des tickets à gratter 85 x 55 mm (fichiers imprimeur).

Lit les 27 SVG de `imprimeur-85x55/` (textes encore modifiables) et écrit dans
`imprimeur-85x55-vectorise/svg/` les mêmes fichiers où chaque <text> est remplacé par un
tracé (<path>) : plus aucune police n'est nécessaire pour les ouvrir ou les imprimer.
Écrit aussi les PDF vectoriels correspondants dans `imprimeur-85x55-vectorise/pdf/` (une page
de 89 x 59 mm par fichier, couleurs RVB) et un PDF de 27 pages qui les réunit tous.

    python3 vectoriser.py
    python3 vectoriser.py imprimeur-85x55-simple    (version sans numéro : SVG et PDF vectorisés
                                                     dans imprimeur-85x55-simple/vectorise/)

Polices : par défaut ce sont les polices de l'aperçu (Anton pour Impact, Zilla Slab Bold pour
Eroika Slab), celles des images validées. Pour vectoriser avec les vraies polices de la charte,
donner leurs fichiers :

    POLICE_IMPACT=/chemin/impact.ttf POLICE_EROIKA=/chemin/EroikaSlab-Normal.otf \
    POLICE_EROIKA_GRAS=/chemin/EroikaSlab-Bold.otf \
    POLICE_EROIKA_GRAS_ITALIQUE=/chemin/EroikaSlab-BoldItalic.otf python3 vectoriser.py

Nécessite : pip install fonttools brotli uharfbuzz cairosvg pypdf
"""
import html
import io
import os
import re
import sys
from pathlib import Path

import cairosvg
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from pypdf import PdfWriter

ICI = Path(__file__).resolve().parent
SOURCE = ICI / "imprimeur-85x55"
SORTIE = ICI / "imprimeur-85x55-vectorise" / "svg"
SORTIE_PDF = ICI / "imprimeur-85x55-vectorise" / "pdf"
APERCU = ICI.parent.parent / ".claude" / "skills" / "galzin-da" / "assets" / "fonts-apercu"

ZILLA = APERCU / "zilla-slab-latin-700-normal.woff2"
ZILLA_IT = APERCU / "zilla-slab-latin-700-italic.woff2"
FICHIERS = {
    # (famille, italique, gras) -> fichier de police
    ("Impact", False, False): os.environ.get("POLICE_IMPACT", APERCU / "anton-latin-400-normal.woff2"),
    ("Eroika Slab", False, False): os.environ.get("POLICE_EROIKA", ZILLA),
    ("Eroika Slab", False, True): os.environ.get("POLICE_EROIKA_GRAS", ZILLA),
    ("Eroika Slab", True, True): os.environ.get("POLICE_EROIKA_GRAS_ITALIQUE", ZILLA_IT),
    ("Eroika Slab", True, False): os.environ.get("POLICE_EROIKA_GRAS_ITALIQUE", ZILLA_IT),
}


class Police:
    def __init__(self, chemin):
        self.chemin = Path(chemin)
        self.tt = TTFont(str(chemin))
        self.tt.flavor = None  # HarfBuzz veut un fichier sfnt brut (pas de woff2)
        tampon = io.BytesIO()
        self.tt.save(tampon)
        self.hb = hb.Font(hb.Face(tampon.getvalue()))
        self.upem = self.tt["head"].unitsPerEm
        self.glyphes = self.tt.getGlyphSet()
        self.ordre = self.tt.getGlyphOrder()
        self.cmap = self.tt.getBestCmap()

    def trace(self, texte, x, y, taille, ancre):
        """Renvoie le tracé SVG du texte (ligne de base en y, ancré en x)."""
        absents = sorted({c for c in texte if ord(c) not in self.cmap and not c.isspace()})
        if absents:
            raise SystemExit(f"Glyphes absents de {self.chemin.name} : {absents} dans « {texte} »")
        tampon = hb.Buffer()
        tampon.add_str(texte)
        tampon.guess_segment_properties()
        hb.shape(self.hb, tampon)  # crénage et ligatures, comme dans le navigateur
        k = taille / self.upem
        largeur = sum(p.x_advance for p in tampon.glyph_positions) * k
        x0 = x - {"start": 0.0, "middle": largeur / 2, "end": largeur}[ancre]
        plume = SVGPathPen(self.glyphes, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        curseur = 0.0
        for info, pos in zip(tampon.glyph_infos, tampon.glyph_positions):
            dx = x0 + (curseur + pos.x_offset) * k
            dy = y - pos.y_offset * k
            self.glyphes[self.ordre[info.codepoint]].draw(TransformPen(plume, (k, 0, 0, -k, dx, dy)))
            curseur += pos.x_advance
        return plume.getCommands()


POLICES = {}


def police(famille, italique, gras):
    chemin = FICHIERS[(famille, italique, gras)]
    if chemin not in POLICES:
        POLICES[chemin] = Police(chemin)
    return POLICES[chemin]


TEXTE = re.compile(r"<text\b([^>]*)>([^<]*)</text>")


def vectoriser(svg):
    def remplace(m):
        a = dict(re.findall(r'([\w:-]+)="([^"]*)"', m.group(1)))
        inconnus = set(a) - {"x", "y", "text-anchor", "font-family", "font-size", "fill",
                             "font-weight", "font-style", "transform"}
        if inconnus:
            raise SystemExit(f"Attribut de texte non géré : {inconnus}")
        texte = html.unescape(m.group(2))
        p = police(a["font-family"], a.get("font-style") == "italic", a.get("font-weight") == "bold")
        d = p.trace(texte, float(a["x"]), float(a["y"]), float(a["font-size"]), a.get("text-anchor", "start"))
        rotation = f' transform="{a["transform"]}"' if "transform" in a else ""
        return f'<path d="{d}" fill="{a["fill"]}"{rotation}/>'

    sortie, n = TEXTE.subn(remplace, svg)
    if "<text" in sortie or "font-family" in sortie:
        raise SystemExit("Il reste du texte non vectorisé.")
    return sortie.replace("</title>", " (textes vectorisés)</title>", 1), n


def simple(dossier):
    """Vectorise les SVG d'un autre dossier : <dossier>/vectorise/*.svg et *.pdf"""
    sortie = dossier / "vectorise"
    sortie.mkdir(exist_ok=True)
    for f in sorted(dossier.glob("galzin-ticket-*.svg")):
        svg, n = vectoriser(f.read_text(encoding="utf-8"))
        (sortie / f"{f.stem}-vectorise.svg").write_text(svg, encoding="utf-8")
        cairosvg.svg2pdf(bytestring=svg.encode("utf-8"), write_to=str(sortie / f"{f.stem}-vectorise.pdf"))
        print(f"{f.name:40s} {n:2d} textes -> tracés")


def main():
    if len(sys.argv) > 1:
        return simple(ICI / sys.argv[1])
    SORTIE.mkdir(parents=True, exist_ok=True)
    SORTIE_PDF.mkdir(parents=True, exist_ok=True)
    pdfs = {}
    sources = sorted(SOURCE.glob("galzin-ticket-*.svg"))
    if len(sources) != 27:
        raise SystemExit(f"27 fichiers attendus dans {SOURCE}, {len(sources)} trouvés.")
    for f in sources:
        svg, n = vectoriser(f.read_text(encoding="utf-8"))
        (SORTIE / f"{f.stem}-vectorise.svg").write_text(svg, encoding="utf-8")
        pdfs[f.stem] = SORTIE_PDF / f"{f.stem}-vectorise.pdf"
        cairosvg.svg2pdf(bytestring=svg.encode("utf-8"), write_to=str(pdfs[f.stem]))
        print(f"{f.name:40s} {n:2d} textes -> tracés")
    # Un seul PDF pour tout ouvrir d'un coup : verso, perdant, puis les gagnants de 01 à 25
    ordre = sorted(pdfs, key=lambda n: (0 if "verso" in n else 1 if "perdant" in n else 2, n))
    reunion = PdfWriter()
    for nom in ordre:
        reunion.append(str(pdfs[nom]))
    reunion.write(str(SORTIE_PDF / "galzin-tickets-85x55-vectorise-27-pages.pdf"))
    print("Polices utilisées :", ", ".join(sorted({p.chemin.name for p in POLICES.values()})))


if __name__ == "__main__":
    sys.exit(main())

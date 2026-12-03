"""Sticker rond « SCANNEZ-MOI ! » à coller sur la PLV Calendrier de l'Avent (Noël), près du QR code.

Usage : python3 build.py
  -> galzin-sticker-scannez-moi.svg            le sticker seul (Ø 70 mm, vectoriel : se redimensionne)
  -> galzin-sticker-scannez-moi-planche-*.svg  planches A4 prêtes à imprimer, une par taille d'affiche :
       A3 -> Ø 70 mm (6 par planche) · A4 -> Ø 50 mm (12) · A5 -> Ø 35 mm (24)
1 unité = 0,1 mm. Fond perdu 2 mm ; trait de coupe dans le calque DECOUPE (à masquer à l'impression).
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, HEROICA, svg, text  # noqa: E402

D, FP = 700, 20                     # diamètre fini, fond perdu
R = D / 2
CR, CF, ROUGE = C["creme"], C["chocolat_fonce"], C["rouge"]
TAILLES = {"A3": (700, 2, 3), "A4": (500, 3, 4), "A5": (350, 4, 6)}   # diamètre, colonnes, rangées


def fleche(cx, cy, rot, k=1.0):
    """Grosse flèche pleine, pointe à droite avant rotation."""
    l, h, t, th = 120 * k, 26 * k, 70 * k, 62 * k   # demi-longueur, demi-hauteur du fût, longueur et demi-hauteur de la pointe
    d = (f"M{-l:.0f} {-h:.0f}H{l - t:.0f}V{-th:.0f}L{l:.0f} 0L{l - t:.0f} {th:.0f}V{h:.0f}H{-l:.0f}Z")
    return (f'<path id="fleche" d="{d}" fill="{ROUGE}" stroke="{CF}" stroke-width="7" stroke-linejoin="round" '
            f'transform="translate({cx} {cy}) rotate({rot})"/>')


def sticker(decoupe=True):
    """Le sticker, centré en (0,0)."""
    L = [f'<g id="FOND"><circle r="{R + FP}" fill="{CR}"/>'
         f'<circle r="{R - 34}" fill="none" stroke="url(#Cuivre)" stroke-width="20"/>'
         f'<circle r="{R - 56}" fill="none" stroke="{ROUGE}" stroke-width="5"/></g>',
         '<g id="TEXTES" transform="rotate(-7)">'
         + text(8, -92, "SCANNEZ-", 128, ROUGE)
         + text(0, 72, "MOI !", 190, ROUGE)
         + '</g>',
         '<g id="FLECHE">' + fleche(30, 182, 30, 0.72) + '</g>']
    if decoupe:
        L.append(f'<g id="DECOUPE"><circle r="{R}" fill="none" stroke="#00A0E0" stroke-width="2"/></g>')
    return "\n".join(L)


def seul():
    c = R + FP
    return svg(D + 2 * FP, D + 2 * FP, f'<g id="STICKER" transform="translate({c} {c})">\n{sticker()}\n</g>',
               "Galzin - Sticker SCANNEZ-MOI (Noël)")


def planche(nom):
    d, cols, rows = TAILLES[nom]
    W, H, k = 2100, 2970, d / D
    pas = d + 2 * FP + 30
    x0, y0 = (W - pas * (cols - 1)) / 2, 190 + (H - 190 - pas * (rows - 1)) / 2 - 20
    L = ['<g id="FOND"><rect width="2100" height="2970" fill="#FFFFFF"/></g>',
         '<g id="NOTICE">' + text(W / 2, 110, f"Stickers « SCANNEZ-MOI ! » pour affiche {nom}  ·  Ø {d // 10} mm  ·  imprimer à 100 %",
                                  44, C["chocolat"], HEROICA, bold=True) + '</g>', '<g id="STICKERS">']
    for r in range(rows):
        for c in range(cols):
            L.append(f'<g transform="translate({x0 + c * pas:.1f} {y0 + r * pas:.1f}) scale({k:.4f})">{sticker()}</g>')
    L.append('</g>')
    return svg(W, H, "\n".join(L), f"Galzin - Planche stickers SCANNEZ-MOI {nom}")


if __name__ == "__main__":
    (HERE / "galzin-sticker-scannez-moi.svg").write_text(seul(), encoding="utf-8")
    for n in TAILLES:
        (HERE / f"galzin-sticker-scannez-moi-planche-{n}.svg").write_text(planche(n), encoding="utf-8")

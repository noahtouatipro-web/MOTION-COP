"""Diplôme « Stagiaire Galzin » A4 paysage (charte Galzin), un fichier par stagiaire.

Usage : python3 build.py "MAEL FAGOT" ["AUTRE NOM" ...]   (sans argument : les noms de STAGIAIRES)
  -> galzin-diplome-stagiaire-<nom>.svg   (1 unité = 0,1 mm, 297 x 210 mm)
Lieu, date et signature restent à remplir à la main sur les pointillés.
"""
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, HEROICA, svg, text, logo, tirets  # noqa: E402

W, H = 2970, 2100
M = W / 2
CH, CF, CR, CA, CU = C["chocolat"], C["chocolat_fonce"], C["creme"], C["caramel"], "#F1C680"
STAGIAIRES = ["MAEL FAGOT"]


def slab(x, y, t, size, fill, italic=False, anchor="middle"):
    return text(x, y, t, size, fill, HEROICA, anchor=anchor, italic=italic, bold=True)


def etoile(cx, cy, r, fill):
    k = r * 0.22
    return (f'<path fill="{fill}" d="M{cx} {cy - r}L{cx + k} {cy - k}L{cx + r} {cy}L{cx + k} {cy + k}'
            f'L{cx} {cy + r}L{cx - k} {cy + k}L{cx - r} {cy}L{cx - k} {cy - k}Z"/>')


def sceau(cx, cy):
    """Sceau cuivré à rubans : « STAGIAIRE CERTIFIÉ »."""
    return (f'<g id="SCEAU"><path fill="{CH}" d="M{cx - 110} {cy + 60}L{cx - 170} {cy + 290}L{cx - 80} {cy + 235}L{cx - 20} {cy + 300}L{cx} {cy + 80}Z"/>'
            f'<path fill="{CH}" d="M{cx + 110} {cy + 60}L{cx + 170} {cy + 290}L{cx + 80} {cy + 235}L{cx + 20} {cy + 300}L{cx} {cy + 80}Z"/>'
            f'<circle cx="{cx}" cy="{cy}" r="175" fill="url(#Cuivre)" stroke="{CF}" stroke-width="12"/>'
            f'<circle cx="{cx}" cy="{cy}" r="148" fill="none" stroke="{CF}" stroke-width="4" stroke-dasharray="4 16" stroke-linecap="round"/>'
            + etoile(cx, cy - 92, 30, CF) + text(cx, cy + 8, "STAGIAIRE", 62, CF) + text(cx, cy + 72, "CERTIFIÉ", 62, CF)
            + slab(cx, cy + 112, "depuis 1938", 26, CF, True) + '</g>')


def diplome(nom):
    lb = max(1300, len(nom) * 0.6 * 220 + 260)          # largeur du bandeau selon la longueur du nom (Impact réelle)
    coins = "".join(f'<path fill="none" stroke="{CA}" stroke-width="8" d="M{x} {y + sy * 170}V{y}H{x + sx * 170}"/>'
                    for x, y, sx, sy in [(150, 150, 1, 1), (W - 150, 150, -1, 1), (150, H - 150, 1, -1), (W - 150, H - 150, -1, -1)])
    return "\n".join([
        f'<g id="FOND"><rect width="{W}" height="{H}" fill="{CR}"/>'
        f'<rect x="70" y="70" width="{W - 140}" height="{H - 140}" rx="30" fill="none" stroke="{CH}" stroke-width="16"/>'
        f'<rect x="105" y="105" width="{W - 210}" height="{H - 210}" rx="16" fill="none" stroke="{CA}" stroke-width="5"/>{coins}</g>',
        '<g id="DECOR">' + etoile(560, 590, 70, CA) + etoile(720, 790, 34, CA) + etoile(2410, 590, 70, CA)
        + etoile(2250, 790, 34, CA) + '</g>',
        '<g id="TEXTES">'
        + text(M, 770, "DIPLÔME", 260, CH)
        + text(M, 905, "DE STAGIAIRE GALZIN", 105, CA, spacing=10)
        + tirets(M - 260, 1005, "g", CA, 0.6) + tirets(M + 260, 1005, "d", CA, 0.6)
        + slab(M, 1025, "décerné à", 64, CH, True)
        + f'<g transform="rotate(-1.5 {M} 1215)"><rect x="{M - lb / 2:.0f}" y="1080" width="{lb:.0f}" height="275" rx="60" '
          f'fill="url(#OrangeRouge)"/></g>'
        + text(M, 1297, nom, 220, CR, rot=-1.5)
        + slab(M, 1475, "pour avoir mis la main à la pâte avec sérieux,", 60, CH)
        + slab(M, 1553, "bonne humeur et un sacré coup de main en boutique !", 60, CH)
        + slab(300, 1800, "Fait à", 48, CH, anchor="start") + slab(300, 1900, "le", 48, CH, anchor="start")
        + f'<path fill="none" stroke="{CH}" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round" '
          f'd="M460 1805H1050M370 1905H1050M1920 1860H2670"/>'
        + slab(2295, 1925, "Pour toute l'équipe Galzin", 44, CH, True)
        + '</g>',
        sceau(M, 1760),
        '<g id="LOGO_MENTIONS">' + logo(M - 150, 125, 300) + '</g>'])


def slug(nom):
    s = unicodedata.normalize("NFKD", nom).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


if __name__ == "__main__":
    for nom in sys.argv[1:] or STAGIAIRES:
        nom = nom.upper()
        (HERE / f"galzin-diplome-stagiaire-{slug(nom)}.svg").write_text(
            svg(W, H, diplome(nom), f"Galzin - Diplôme de stagiaire - {nom}"), encoding="utf-8")

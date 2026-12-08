"""Affiche A3 « La galette des rois » — 10 fèves Les Minions à collectionner (charte Galzin).

Usage : python3 build.py  ->  galzin-galette-des-rois-A3.svg (à ouvrir dans Illustrator).
Unités : 1 unité = 0,1 mm (A3 = 2970 x 4200).

À compléter avant impression (voir CONTENU ci-dessous) :
  - la photo de la galette (PNG détouré dans images/galette.png) ;
  - les prix (ovales vides tant qu'ils ne sont pas confirmés) ;
  - la date de lancement.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, HEROICA, svg, text, image, logo, ovale_prix, tirets, photo  # noqa: E402

W, H = 2970, 4200

# ── CONTENU — à modifier ici
GALETTE = HERE / "images" / "galette.png"      # si le fichier existe, il remplace l'emplacement photo
# galette frangipane Ø 20 / 24 / 28 cm (articles 1255 / 1257 / 1259) ; vide = ovale vide
PRIX = [("4 PARTS", "17,90€"), ("6 PARTS", "19,90€"), ("8 PARTS", "25,90€")]
DATE = ("DÈS LE", "2 JANV.")
RANG_ARRIERE = [1, 2, 3, 4, 5]
RANG_AVANT = [6, 7, 10, 8, 9]


def feve(n, cx, top, h):
    w = h * 0.72
    ombre = (f'<ellipse cx="{cx:.0f}" cy="{top + h - 12:.0f}" rx="{w * 0.36:.0f}" ry="26" '
             f'fill="{C["chocolat_fonce"]}" fill-opacity="0.22"/>')
    return ombre + image(HERE / "images" / f"feve-{n:02d}.png", cx - w / 2, top, w, h, 700, id=f"feve-{n:02d}")


def affiche():
    L = [f'<g id="FOND"><rect width="{W}" height="{H}" fill="{C["creme"]}"/></g>']
    L.append(
        '<g id="VAGUES">'
        f'<path fill="{C["chocolat"]}" d="M0 0H{W}V1090C2300 1290 1500 1010 800 1170C450 1250 200 1260 0 1220Z"/>'
        f'<path fill="none" stroke="{C["caramel"]}" stroke-width="14" d="M0 1270C200 1310 450 1300 800 1220'
        f'C1500 1060 2300 1340 {W} 1140"/>'
        f'<path fill="{C["chocolat"]}" d="M0 3330C900 3170 1900 3470 {W} 3240V{H}H0Z"/>'
        f'<path fill="none" stroke="{C["caramel"]}" stroke-width="14" d="M0 3270C900 3110 1900 3410 {W} 3180"/>'
        '</g>')

    # photo héros : la galette
    if GALETTE.exists():
        gal = image(GALETTE, 385, 1290, 2200, 980, 2200, id="galette")
    else:
        gal = photo(585, 1340, 1800, 860, "PHOTO GALETTE (à fournir)")
    rang_arr = ''.join(feve(n, 540 + 540 * i, 2500, 560) for i, n in enumerate(RANG_ARRIERE))
    rang_av = ''.join(feve(n, 270 + 540 * i, 2760, 660) for i, n in enumerate(RANG_AVANT))
    L.append(f'<g id="PHOTOS">{gal}<g id="FEVES_RANG_ARRIERE">{rang_arr}</g><g id="FEVES_RANG_AVANT">{rang_av}</g></g>')

    L.append(
        '<g id="TEXTES">'
        + text(1790, 560, "LA GALETTE", 460, C["creme"])
        + text(1790, 940, "des rois", 340, C["cuivre_clair"], HEROICA, italic=True, bold=True)
        + tirets(1010, 840, "g", C["cuivre_clair"], 1.5) + tirets(2570, 840, "d", C["cuivre_clair"], 1.5)
        # bandeau orange-rouge : l'info clé
        + f'<g transform="rotate(-2 {W/2} 2360)"><rect x="150" y="2245" width="{W - 300}" height="230" rx="60" '
          f'fill="url(#OrangeRouge)"/></g>'
        + text(W / 2, 2418, "10 FÈVES LES MINIONS À COLLECTIONNER", 158, C["blanc"], rot=-2)
        + text(W / 2, 4085, "Quel champion se cache dans votre galette ?", 104, C["cuivre_clair"], HEROICA,
               italic=True, bold=True)
        + '</g>')

    prix = ""
    for (parts, p), cx in zip(PRIX, (540, 1485, 2430)):
        prix += text(cx, 3640, parts, 130, C["creme"], spacing=6) + ovale_prix(cx, 3810, 380, 150, p, "cuivre", rot=-4)
    L.append(f'<g id="PRIX">{prix}</g>')

    L.append(
        '<g id="LOGO_MENTIONS">'
        + logo(110, 100, 540)
        + f'<g id="DATE" transform="rotate(8 2540 1480)"><circle cx="2540" cy="1480" r="250" fill="url(#OrangeRouge)" '
          f'stroke="{C["creme"]}" stroke-width="20"/>'
        + text(2540, 1440, DATE[0], 110, C["blanc"]) + text(2540, 1590, DATE[1], 150, C["blanc"]) + '</g>'
        + text(W - 60, H - 40, "Photos non contractuelles", 46, C["creme"], HEROICA, "end", italic=True)
        + '</g>')
    return svg(W, H, "\n".join(L), "Galzin - Galette des rois A3")


if __name__ == "__main__":
    s = affiche()
    out = HERE / "galzin-galette-des-rois-A3.svg"
    out.write_text(s, encoding="utf-8")
    print(f"{out.name} : {len(s) / 1e6:.1f} Mo")

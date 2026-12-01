"""PLV A6 vertical « RÉSERVÉ — Restaurant Galzin » (charte galzin-da).

Usage : python3 build.py
  -> galzin-reserve-A6.svg            version simple
  -> galzin-reserve-A6-nom-heure.svg  version avec lignes « Au nom de » / « Heure »
  -> galzin-reserve-planche-A4.svg    4 x A6 sur une feuille A4 (2 de chaque, à découper)
Unités : 1 unité = 0,1 mm (A6 = 1050 x 1480).
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, HEROICA, svg, text, logo, tirets  # noqa: E402

W, H = 1050, 1480


def carte(champs=False):
    L = [f'<g id="FOND"><rect width="{W}" height="{H}" fill="{C["creme"]}"/></g>']
    bas = 1290 if champs else 1250
    L.append(
        '<g id="VAGUES">'
        f'<path fill="{C["chocolat"]}" d="M0 0H{W}V330C820 420 560 300 300 360C180 388 80 400 0 392Z"/>'
        f'<path fill="none" stroke="{C["caramel"]}" stroke-width="9" '
        f'd="M0 430C80 438 180 426 300 398C560 338 820 458 {W} 368"/>'
        f'<path fill="{C["chocolat"]}" d="M0 {bas + 40}C300 {bas - 40} 700 {bas + 70} {W} {bas - 10}V{H}H0Z"/>'
        f'<path fill="none" stroke="{C["caramel"]}" stroke-width="9" '
        f'd="M0 {bas}C300 {bas - 80} 700 {bas + 30} {W} {bas - 50}"/>'
        '</g>')
    L.append('<g id="LOGO_MENTIONS">' + logo(W / 2 - 170, 30, 340)
             + text(W / 2, H - 55, "Maison fondée en 1938", 50, C["creme"], HEROICA, italic=True, bold=True)
             + '</g>')
    if not champs:
        T = (text(W / 2, 800, "RÉSERVÉ", 265, C["chocolat"], IMPACT)
             + tirets(175, 935, "g", C["caramel"], 0.8) + tirets(875, 935, "d", C["caramel"], 0.8)
             + text(W / 2, 965, "Restaurant", 105, C["caramel"], HEROICA, italic=True, bold=True)
             + text(W / 2, 1140, "Galzin", 190, C["chocolat"], HEROICA, bold=True))
    else:
        T = (text(W / 2, 720, "RÉSERVÉ", 245, C["chocolat"], IMPACT)
             + tirets(110, 830, "g", C["caramel"], 0.65) + tirets(940, 830, "d", C["caramel"], 0.65)
             + text(W / 2, 855, "Restaurant Galzin", 82, C["caramel"], HEROICA, italic=True, bold=True))
        for y, lab in ((1020, "AU NOM DE"), (1170, "HEURE")):
            T += (text(110, y, lab, 58, C["chocolat"], IMPACT, anchor="start")
                  + f'<path d="M{110 + (330 if lab == "AU NOM DE" else 210)} {y}H940" stroke="{C["chocolat"]}" '
                    f'stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round" fill="none"/>')
    L.append('<g id="TEXTES">' + T + '</g>')
    return "\n".join(L)


def planche():
    cartes = [carte(False), carte(False), carte(True), carte(True)]
    out = [f'<rect width="2100" height="2970" fill="#FFFFFF"/>']
    for i, c in enumerate(cartes):
        x, y = (i % 2) * W, (i // 2) * H + 5
        out.append(f'<g id="CARTE_{i + 1}" transform="translate({x} {y})">{c}</g>')
    # traits de coupe
    out.append('<g id="TRAITS_DE_COUPE" stroke="#999999" stroke-width="2" stroke-dasharray="20 15">'
               f'<path d="M1050 0V2970M0 1485H2100"/></g>')
    return svg(2100, 2970, "\n".join(out), "Galzin - Réservé A6 planche A4")


if __name__ == "__main__":
    (HERE / "galzin-reserve-A6.svg").write_text(svg(W, H, carte(False), "Galzin - Réservé A6"), encoding="utf-8")
    (HERE / "galzin-reserve-A6-nom-heure.svg").write_text(
        svg(W, H, carte(True), "Galzin - Réservé A6 nom heure"), encoding="utf-8")
    (HERE / "galzin-reserve-planche-A4.svg").write_text(planche(), encoding="utf-8")
    print("OK")

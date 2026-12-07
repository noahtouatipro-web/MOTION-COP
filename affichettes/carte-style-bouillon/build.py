"""Carte Galzin « sur place » dans le style bouillon (bandes hachurées, titres condensés, lignes centrées
façon machine à écrire, prix en couleur). Propositions : la carte des pizzas en 3 ambiances.

Usage : python3 build.py  ->  galzin-carte-pizzas-<theme>.svg (A4, 1 unité = 0,1 mm)
Polices : Impact (titres) + Courier New (lignes) ; l'aperçu remplace par Anton + Courier Prime.
"""
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, svg, text  # noqa: E402

W, H = 2100, 2970
MONO = "Courier New"
THEMES = {
    "rouge":    dict(fond="#FFFDF9", encre="#2A2422", doux="#4A423E", titre="#E30F20", prix="#E30F20", hachure="#E30F20", ombre="#F4A9AE"),
    "chocolat": dict(fond=C["creme"], encre=C["chocolat_fonce"], doux="#6B4A35", titre=C["chocolat"], prix="#E30F20", hachure=C["caramel"], ombre="#D9B48F"),
    "ardoise":  dict(fond=C["chocolat_fonce"], encre=C["creme"], doux="#E3CDB3", titre=C["cuivre_clair"], prix=C["cuivre_clair"], hachure=C["caramel"], ombre="#7A4A26"),
}

PIZZAS = [
    ("PIZZAS SAUCE TOMATE", [
        ("Marguarita", "emmental, mozzarella, olives", "9,50"),
        ("Romaine", "emmental, mozzarella, jambon blanc, olives", "10,90"),
        ("Reine", "emmental, mozzarella, jambon, champignons, olives", "11,50"),
        ("Végétarienne", "emmental, mozzarella, champignons, tomates séchées, oignons, poivrons, olives", "11,50"),
        ("4 Fromages", "emmental, mozzarella, roquefort, chèvre, olives", "12,50"),
        ("Bolognaise", "emmental, mozzarella, viande hachée, oignons, olives", "12,50"),
        ("Poulet", "emmental, mozzarella, poulet, pommes de terre, oignons, ketchup, olives", "13,00"),
        ("Poulet basquaise", "emmental, mozzarella, poulet, oignons, poivrons, olives", "13,00"),
    ]),
    ("PIZZAS SAUCE BARBECUE", [
        ("Carnivore", "emmental, mozzarella, poulet, viande hachée, olives", "13,50"),
    ]),
    ("PIZZAS CRÈME FRAÎCHE", [
        ("Alsacienne", "emmental, mozzarella, lardons, oignons, olives", "11,50"),
        ("Crémière", "emmental, mozzarella, jambon blanc, olives", "11,50"),
        ("Chèvre miel", "emmental, mozzarella, chèvre, miel", "12,00"),
        ("Indienne", "emmental, mozzarella, poulet, oignons, curry, olives", "12,50"),
        ("Kebab", "emmental, mozzarella, poulet kebab, olives", "12,50"),
        ("Tartiflette", "emmental, mozzarella, lardons, pommes de terre, oignons, reblochon, olives", "13,00"),
    ]),
]


def e(s):
    return escape(str(s), quote=False)


def mono(y, txt, size, fill, bold=False, prix=None, cprix=None, spacing=0):
    """Ligne centrée en machine à écrire ; le prix (optionnel) suit dans sa couleur, en gras."""
    b = ' font-weight="bold"' if bold else ""
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    p = f'<tspan fill="{cprix}" font-weight="bold">  {e(prix)}</tspan>' if prix else ""
    return (f'<text x="{W / 2:.0f}" y="{y:.0f}" text-anchor="middle" font-family="{MONO}" font-size="{size}" '
            f'fill="{fill}"{b}{sp} xml:space="preserve">{e(txt)}{p}</text>')


def hachures(y, h, color, id):
    pas, d = 15, []
    x = -h
    while x < W + h:
        d.append(f"M{x} {y + h}L{x + h} {y}")
        x += pas
    return (f'<clipPath id="clip-{id}"><rect x="0" y="{y}" width="{W}" height="{h}"/></clipPath>'
            f'<path id="{id}" clip-path="url(#clip-{id})" d="{"".join(d)}" fill="none" stroke="{color}" stroke-width="5"/>')


def entete(t):
    cx = W / 2
    return ('<g id="ENTETE">'
            + text(cx, 345, "LA CARTE", 78, t["titre"], spacing=6)
            + f'<g transform="rotate(-4 {cx} 560)">'
            + text(cx + 10, 632, "GALZIN", 300, t["ombre"], spacing=10)
            + text(cx, 620, "GALZIN", 300, t["titre"], spacing=10) + '</g>'
            + text(cx, 760, "MAISON FONDÉE EN 1938", 62, t["titre"], spacing=5)
            + '</g>')


def carte_pizzas(nom):
    t = THEMES[nom]
    L = [f'<g id="FOND"><rect width="{W}" height="{H}" fill="{t["fond"]}"/></g>',
         '<g id="HACHURES">' + hachures(70, 95, t["hachure"], "bande-haut") + hachures(H - 165, 95, t["hachure"], "bande-bas") + '</g>',
         entete(t), '<g id="CARTE">']
    y = 800
    for titre, plats in PIZZAS:
        y += 118
        L.append(text(W / 2, y, titre, 84, t["titre"], spacing=3))
        y += 22
        for n, ingr, prix in plats:
            y += 52
            L.append(mono(y, n.upper(), 41, t["encre"], bold=True, prix=prix, cprix=t["prix"]))
            y += 34
            L.append(mono(y, ingr.upper(), 28, t["doux"]))
    y += 96
    L.append(mono(y, "INGRÉDIENT SUPPLÉMENTAIRE", 36, t["encre"], bold=True, prix="1,00", cprix=t["prix"]))
    L.append('</g>')
    L.append('<g id="MENTIONS">'
             + mono(H - 262, "PIZZAS DE 32 CM, SERVIES SUR PLACE.", 23, t["encre"], bold=True)
             + mono(H - 230, "PRIX NETS EN EUROS TTC, SERVICE COMPRIS.", 23, t["encre"], bold=True)
             + mono(H - 198, "LISTE DES ALLERGÈNES DISPONIBLE SUR DEMANDE.", 23, t["encre"], bold=True) + '</g>')
    return svg(W, H, "\n".join(L), f"Galzin - Carte des pizzas (style bouillon, {nom})"), y


if __name__ == "__main__":
    for n in THEMES:
        s, y = carte_pizzas(n)
        (HERE / f"galzin-carte-pizzas-{n}.svg").write_text(s, encoding="utf-8")
    print("fin du contenu y =", y, "/ mentions à", H - 262)

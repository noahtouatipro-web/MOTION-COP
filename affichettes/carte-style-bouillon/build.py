"""Carte Galzin « sur place » recto verso, univers brasserie / bouillon, en 2 colonnes pour un texte plus gros.

Usage : python3 build.py  ->  galzin-carte-<style>.svg  (5 styles autour de la brasserie chocolat)
  Un seul SVG par style : RECTO (à manger) et VERSO (boissons) côte à côte, A3 (1 unité = 0,1 mm).
  Calque PLANS_DE_TRAVAIL : 2 rectangles A3 à convertir en plans de travail dans Illustrator.
Le corps du texte est calculé automatiquement : le plus gros possible qui tient sur les deux faces.
"""
import re
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, HEROICA, svg, logo, tirets  # noqa: E402

W, H, ECART = 2970, 4200, 300
MONO = "Courier New"
ROUGE = "#E30F20"

# ------------------------------------------------------------------ contenu ------------------
E, N, S = "e", "n", "s"     # article (nom, description, prix) · note · sous-titre
RECTO = [
    ("ENTRÉES", [
        (E, "Tielle maison Galzin", "Recette sétoise, salade verte", "5,00"),
        (E, "Assiette de charcuterie", "Coppa, jambon blanc, jambon cru de l'Aveyron, tomates, cornichons, salade verte", "5,50"),
        (E, "Assiette de crudités", "Salade verte, tomates, carottes râpées, concombre, champignons frais, oignons rouges, croûtons maison", "5,00"),
        (E, "Farçou aveyronnais et sa salade verte", "Farçou maison (galette de légumes, viande de porc, ail, sel, poivre), petits lardons, salade verte", "5,00"),
        (E, "Entrée du moment", "Sélection d'un de nos produits traiteur, proposition du jour et son accompagnement (salade verte, légumes frais, vinaigrette maison)", "5,00"),
        (E, "Assiette de frites", None, "3,50"),
    ]),
    ("SALADES REPAS", [
        (E, "Salade aveyronnaise", "Salade verte, tomates, jambon cru de l'Aveyron, roquefort des Fleurines, cerneaux de noix, croûtons maison", "12,90"),
        (E, "Salade César", "Salade verte, poulet crispy, sauce césar, croûtons maison, tomates cerises, grana padano, œuf dur", "12,90"),
        (E, "Salade landaise", "Salade verte, champignons frais, gésiers, magret fumé, tomates cerises, oignons croustillants", "13,90"),
    ]),
    ("PLATS", [
        (E, "Pomme de terre savoyarde", "Pomme de terre au four, fromage à raclette, coppa, jambon blanc, jambon cru, cornichon, salade verte", "13,70"),
        (E, "Pièce du boucher, frites", "Pièce de bœuf (voir suggestion du jour), frites du chef. Entrecôte, selon arrivage : supplément 6,00. Sauce roquefort, échalotes ou poivre : supplément 1,00", "15,90"),
        (E, "Camembert braisé", "Camembert entier, coppa, jambon blanc, jambon cru de l'Aveyron, salade verte et sa vinaigrette maison", "13,70"),
        (E, "Burger maison Galzin", "Pain burger maison, steak haché de bœuf (120-150 g), fromage à raclette, bacon grillé, salade, tomate, oignons rouges et sa sauce burger, frites du chef et salade verte", "14,90"),
        (E, "Burger Crousty et sa salade verte", "Pain burger maison, poulet crispy, fromage cheddar, salade, tomate, oignons rouges, sauce burger", "14,50"),
        (E, "Tartare de bœuf", "Viande Aubrac hachée au couteau (180 g), câpres, oignons rouges, pesto, grana padano, sauce anglaise (Worcestershire), frites du chef et salade verte", "15,90"),
        (E, "Risotto de légumes", "Risotto du chef, déglacé au vin blanc et ses petits légumes de saison", "13,70"),
        (N, "Plat du jour et burgers aussi à emporter"),
    ]),
    ("PIZZAS 32 CM", [
        (N, "Toutes nos pizzas sont garnies d'emmental et de mozzarella"),
        (S, "Sauce tomate"),
        (E, "Margherita", "Olives", "9,50"),
        (E, "Romaine", "Jambon blanc, olives", "10,90"),
        (E, "Reine", "Jambon, champignons, olives", "11,50"),
        (E, "Végétarienne", "Champignons, tomates séchées, oignons, poivrons, olives", "11,50"),
        (E, "4 fromages", "Roquefort, chèvre, olives", "12,50"),
        (E, "Bolognaise", "Viande hachée, oignons, olives", "12,50"),
        (E, "Poulet", "Poulet, pommes de terre, oignons, ketchup, olives", "13,00"),
        (E, "Poulet basquaise", "Poulet, oignons, poivrons, olives", "13,00"),
        (S, "Sauce barbecue"),
        (E, "Carnivore", "Poulet, viande hachée, olives", "13,50"),
        (S, "Sauce crème fraîche"),
        (E, "Alsacienne", "Lardons, oignons, olives", "11,50"),
        (E, "Crémière", "Jambon blanc, olives", "11,50"),
        (E, "Chèvre miel", "Chèvre, miel", "12,00"),
        (E, "Indienne", "Poulet, oignons, curry, olives", "12,50"),
        (E, "Kebab", "Poulet kebab, olives", "12,50"),
        (E, "Tartiflette", "Lardons, pommes de terre, oignons, reblochon, olives", "13,00"),
        (E, "Ingrédient supplémentaire", None, "1,00"),
    ]),
    ("MENUS PITCHOU", [
        (E, "Menu Pitchou 1", "Jambon blanc, frites du chef ou salade verte, sirop à l'eau", "7,50"),
        (E, "Menu Pitchou 2", "Tender de poulet, frites du chef ou salade verte, sirop à l'eau", "8,50"),
    ]),
    ("DESSERTS", [
        (E, "Pâtisserie individuelle du moment", None, "4,50"),
        (E, "Mousse au chocolat maison", None, "4,50"),
        (E, "Crème brûlée", None, "4,50"),
        (E, "Panna cotta fruits rouges", None, "4,50"),
    ]),
]

VERSO = [
    ("BOISSONS CHAUDES", [
        (E, "Café ou déca", None, "1,50"), (E, "Café noisette", None, "1,60"), (E, "Café double ou déca double", None, "2,40"),
        (E, "Café crème", None, "2,70"), (E, "Petit chocolat", None, "2,20"), (E, "Grand chocolat", None, "2,70"),
        (E, "Cappuccino", None, "2,70"), (E, "Thé ou infusion", None, "2,70"),
    ]),
    ("VIENNOISERIES", [
        (E, "Croissant", None, "1,20"), (E, "Chocolatine", None, "1,30"), (E, "Pain aux raisins", None, "1,70"),
        (S, "Petit déjeuner"),
        (E, "Café + croissant ou chocolatine", None, "2,20"),
        (E, "Boisson chaude + croissant ou chocolatine + verre de jus d'orange", None, "5,50"),
    ]),
    ("BOISSONS FRAÎCHES", [
        (E, "Sodas 33 cl", "Ice Tea, Coca-Cola, Coca Zéro, Fanta orange, Oasis tropical, Orangina, Maid orange", "2,00"),
        (E, "Sodas 50 cl", "Ice Tea, Coca-Cola, Coca Zéro, Fanta orange, Oasis tropical, Orangina", "2,70"),
        (E, "Capri-Sun multivitaminé 25 cl", None, "1,60"), (E, "Red Bull 25 cl", None, "3,00"),
        (E, "Jus d'orange frais", None, "3,50"),
        (S, "Fabrication artisanale"),
        (E, "Limonade citron La Templière", None, "3,00"),
        (E, "Jus de fruits « Pressoir de Provence » 25 cl", "Nectar poire, orange carotte, pomme ou ananas goyave", "3,80"),
        (E, "Grenade bio « Pressoir de Provence » 25 cl", None, "3,90"),
    ]),
    ("EAUX ET SIROPS", [
        (E, "Vittel ou San Pellegrino 50 cl", None, "2,90"),
        (E, "Vittel, Evian ou San Pellegrino 1 L", "Bouteille en verre", "4,50"),
        (E, "Sirop à l'eau", "Fraise, menthe, grenadine ou citron", "2,30"),
    ]),
    ("BIÈRES", [
        (E, "Pression 25 cl", "Blanche, ambrée ou blonde", "4,00"), (E, "Panaché", None, "4,00"), (E, "Monaco", None, "4,50"),
        (E, "La Templière, bière de légende", "Blanche, ambrée ou blonde", "4,50"),
    ]),
    ("APÉRITIFS", [
        (E, "Martini Rosso ou Bianco 5 cl", None, "4,50"), (E, "Pastis 51 ou Ricard 2 cl", None, "3,50"),
        (E, "Gentiane de Cette 5 cl", "Servie fraîche, merveilleux prélude à un repas gourmand", "4,50"),
        (E, "Anis Cristal 2 cl", "Anisette de la célèbre recette de Manuel Liminanas", "4,00"),
        (E, "Anis Cristal N.A. 2 cl", "Anisette sans alcool", "4,50"),
    ]),
    ("COCKTAILS", [
        (E, "Lillet rosé tonic", "Cocktail du bassin d'Arcachon", "8,50"),
        (E, "Spritz original", "Aperol, vin mousseux, tranche de citron", "8,50"),
        (E, "Spritz sétois", "Gentiane de Cette, vin mousseux", "8,50"),
        (S, "Sans alcool"),
        (E, "Gin tonic Sober 0°", None, "8,50"), (E, "Rhum 0° coca", None, "8,50"),
        (E, "Whisky 0° orange ou coca", None, "8,50"), (E, "Virgin mojito menthe fraîche", None, "8,50"),
    ]),
    ("DIGESTIFS", [
        (E, "Diplomatico Réserve 4 cl", "Notes d'orange, caramel anglais, réglisse", "8,00"),
        (E, "Rhum Don Papa Baroko 4 cl", "Notes de fruits confits", "8,00"),
        (E, "Rhum Eminente Réserve 7 ans 4 cl", "Rhum de Cuba, notes de café, chocolat", "9,50"),
        (E, "Ballantine's Finest 4 cl", None, "5,50"),
        (E, "Gin Belle Rive méditerranéen 4 cl", "Gin français, palette aromatique délicieusement subtile", "7,50"),
        (E, "Gin Tanqueray N° Ten 4 cl", "Le seul gin élaboré avec des fruits frais", "8,00"),
        (E, "Loco Loco 5 cl", "Liqueurs made in Occitanie : menthe folle, pêche, pomme ou vert givré (citron givré)", "4,50"),
    ]),
    ("CHAMPAGNE ET VINS", [
        (E, "Champagne Piper-Heidsieck 75 cl", "La bouteille, avec accompagnement", "95,00"),
        (E, "Verre de vin de la région à l'honneur", None, "3,50"),
        (N, "Demandez notre carte des vins"),
    ]),
]
MENTIONS = {"RECTO": ["Prix nets en euros TTC, service compris. Liste des allergènes disponible sur demande."],
            "VERSO": ["L'abus d'alcool est dangereux pour la santé, à consommer avec modération.", "Prix nets en euros TTC, service compris."]}
SURTITRE = {"RECTO": "LA CARTE", "VERSO": "LES BOISSONS"}

# ------------------------------------------------------------------ styles -------------------
STYLES = {
    # la base validée : cadre double filet, logo rond, 2 colonnes, prix à droite
    "brasserie": dict(fond=C["creme"], encre=C["chocolat_fonce"], doux="#6B4A35", titre=C["chocolat"], prix=ROUGE, deco=C["caramel"],
                      nom=(HEROICA, True, False), desc=(HEROICA, False, False), centre=False, rd=0.76, rt=2.0, marge=250, y0=640,
                      tete="cadre", titres="filets"),
    # la signature Galzin : bandeau chocolat ondulé, liseré caramel, tirets autour des titres
    "vagues": dict(fond=C["creme"], encre=C["chocolat_fonce"], doux="#6B4A35", titre=C["chocolat"], prix=ROUGE, deco=C["caramel"],
                   nom=(HEROICA, True, False), desc=(HEROICA, False, False), centre=False, rd=0.76, rt=2.0, marge=220, y0=700,
                   tete="vagues", titres="tirets"),
    # le bistrot dans nos couleurs : nappe vichy chocolat, bandeaux pleins, noms en Impact
    "bistrot-chocolat": dict(fond=C["creme"], encre=C["chocolat_fonce"], doux="#6B4A35", titre=C["chocolat"], prix=ROUGE, deco=C["chocolat"],
                             nom=(IMPACT, False, True), desc=(HEROICA, False, False), centre=False, rd=0.72, rt=1.75, marge=200, y0=640,
                             tete="vichy", titres="bandeau"),
    # mélange des deux : vichy caramel + bandeaux chocolat, mais noms en Eroika Slab comme la brasserie
    "brasserie-vichy": dict(fond=C["creme"], encre=C["chocolat_fonce"], doux="#6B4A35", titre=C["chocolat"], prix=ROUGE, deco=C["caramel"],
                            nom=(HEROICA, True, False), desc=(HEROICA, False, False), centre=False, rd=0.76, rt=1.75, marge=210, y0=640,
                            tete="vichy", titres="bandeau"),
    # version ardoise : fond chocolat foncé, textes crème, titres et prix cuivrés
    "ardoise": dict(fond=C["chocolat_fonce"], encre=C["creme"], doux="#E3CDB3", titre=C["cuivre_clair"], prix=C["cuivre_clair"], deco=C["caramel"],
                    nom=(HEROICA, True, False), desc=(HEROICA, False, False), centre=False, rd=0.76, rt=2.0, marge=250, y0=640,
                    tete="cadre", titres="filets"),
}
GOUTTIERE = 140


# ------------------------------------------------------------------ mesure -------------------
def largeur(txt, police, taille, gras=False):
    """Largeur estimée (prudente) : exacte en Courier, approchée pour Impact et Eroika Slab."""
    if police == MONO:
        return 0.6 * taille * len(txt)
    w = 0.0
    for ch in txt:
        if police == IMPACT:
            w += 0.22 if ch == " " else 0.29 if ch in "I1.,'’:;!-" else 0.66 if ch in "MW" else 0.5
        else:
            w += (0.27 if ch == " " else 0.31 if ch in "iljtfr.,'’:;!()-I1" else 0.86 if ch in "mwMW" else
                  0.68 if ch.isupper() else 0.56)
    # Eroika Slab réelle (Illustrator) est ~15 % plus large que Zilla Slab (aperçu) : calibré sur capture, avec marge
    return w * taille * (1.04 if gras else 1.0) * (1.0 if police == IMPACT else 1.22)


def coupe(txt, police, taille, maxw, gras=False):
    L, cur = [], ""
    for m in txt.split():
        essai = (cur + " " + m).strip()
        if cur and largeur(essai, police, taille, gras) > maxw:
            L.append(cur); cur = m
        else:
            cur = essai
    return L + [cur]


def t(x, y, txt, taille, fill, police, gras=False, anchor="start", italic=False, spacing=0):
    a = (' font-weight="bold"' if gras else "") + (' font-style="italic"' if italic else "")
    a += f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" font-family="{police}" font-size="{taille:.1f}" '
            f'fill="{fill}"{a} xml:space="preserve">{escape(txt, quote=False)}</text>')


# ------------------------------------------------------------------ composition --------------
def section(st, x, y, cw, titre, articles, s, k):
    """Dessine une rubrique dans une colonne ; renvoie (svg, y bas). k = aération verticale."""
    L, cx = [], x + cw / 2
    pn, gn, capn = st["nom"]
    pd, gd, capd = st["desc"]
    ts, ds = s * st["rt"], s * st["rd"]
    y += s * 1.5 * k
    if st["titres"] == "bandeau":
        L.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{cw:.0f}" height="{ts * 1.28:.0f}" fill="{st["titre"]}"/>')
        L.append(t(cx, y + ts * 1.02, titre, ts, st["fond"], IMPACT, anchor="middle", spacing=3))
        y += ts * 1.28
    else:
        y += ts * 0.8
        L.append(t(cx, y, titre, ts, st["titre"], IMPACT, anchor="middle", spacing=3))
        if st["titres"] == "tirets":
            d = largeur(titre, IMPACT, ts) / 2 + ts * 0.5
            L.append(tirets(cx - d, y - ts * 0.36, "g", st["deco"], ts / 150) + tirets(cx + d, y - ts * 0.36, "d", st["deco"], ts / 150))
        if st["titres"] == "filets":
            d = largeur(titre, IMPACT, ts) / 2 + ts * 0.45
            for sg in (-1, 1):
                L.append(f'<path d="M{cx + sg * d:.0f} {y - ts * 0.33:.0f}H{(x if sg < 0 else x + cw):.0f}" stroke="{st["deco"]}" stroke-width="5"/>')
        y += ts * 0.18
    y += s * 0.25
    for a in articles:
        if a[0] == S:
            y += s * 1.45
            L.append(t(cx if st["centre"] else x, y, a[1].upper(), s * 0.86, st["titre"], IMPACT if pn != MONO else MONO, gras=pn == MONO,
                       anchor="middle" if st["centre"] else "start", spacing=4))
            y += s * 0.1
            continue
        if a[0] == N:
            for l in coupe(a[1].upper() if capd else a[1], pd, ds, cw, True):
                y += ds * 1.3
                L.append(t(cx if st["centre"] else x, y, l, ds, st["titre"], pd, gras=True, italic=pd == HEROICA,
                           anchor="middle" if st["centre"] else "start"))
            y += s * 0.2
            continue
        _, nom, desc, prix = a
        nom = nom.upper() if capn else nom
        y += s * 0.42 * k
        if st["centre"]:
            ls = coupe(nom + "  " + prix, pn, s, cw, gn)
            for i, l in enumerate(ls):
                y += s * 1.16
                if i == len(ls) - 1 and l.endswith(prix):
                    L.append(f'<text x="{cx:.0f}" y="{y:.0f}" text-anchor="middle" font-family="{pn}" font-size="{s:.1f}" font-weight="bold" '
                             f'fill="{st["encre"]}" xml:space="preserve">{escape(l[:-len(prix)], quote=False)}<tspan fill="{st["prix"]}">{prix}</tspan></text>')
                else:
                    L.append(t(cx, y, l, s, st["encre"], pn, gras=True, anchor="middle"))
        else:
            wp = largeur(prix, pn, s, True) + s * 0.9
            ls = coupe(nom, pn, s, cw - wp, gn)
            for i, l in enumerate(ls):
                y += s * 1.16
                L.append(t(x, y, l, s, st["encre"], pn, gras=gn, spacing=1 if pn == IMPACT else 0))
            L.append(t(x + cw, y, prix, s, st["prix"], pn, gras=True, anchor="end"))
        if desc:
            for l in coupe(desc.upper() if capd else desc, pd, ds, cw - (0 if st["centre"] else s * 0.5), gd):
                y += ds * 1.24
                L.append(t(cx if st["centre"] else x, y, l, ds, st["doux"], pd, gras=gd, anchor="middle" if st["centre"] else "start"))
    return "\n".join(L), y


def colonnes(st, sections, s, k=(1.0, 1.0)):
    """Répartit les rubriques sur 2 colonnes (coupure la plus équilibrée) ; renvoie (svg, hauteur max, bas de chaque colonne)."""
    cw = (W - 2 * st["marge"] - GOUTTIERE) / 2
    hs = [section(st, 0, 0, cw, ti, ar, s, 1.0)[1] for ti, ar in sections]
    cut = min(range(1, len(sections)), key=lambda i: max(sum(hs[:i]), sum(hs[i:])))
    out, bas = [], []
    for c, part in enumerate((sections[:cut], sections[cut:])):
        y = st["y0"]
        for ti, ar in part:
            g, y = section(st, st["marge"] + c * (cw + GOUTTIERE), y, cw, ti, ar, s, k[c])
            out.append(g)
        bas.append(y)
    return "\n".join(out), max(bas), bas


def hachures(y, h, color):
    pas, d, x = 17, [], -h
    while x < W:
        x1, y1, x2, y2 = x, y + h, x + h, y
        if x1 < 0:
            y1 += x1; x1 = 0
        if x2 > W:
            y2 += x2 - W; x2 = W
        d.append(f"M{x1} {y1}L{x2} {y2}")
        x += pas
    return f'<path d="{"".join(d)}" fill="none" stroke="{color}" stroke-width="6"/>'


def vichy(y, color, q=45, rangs=3):
    plein, demi = [], []
    for r in range(rangs):
        for c in range(W // q):
            if r % 2 == 0 and c % 2 == 0:
                plein.append(f"M{c * q} {y + r * q}h{q}v{q}h{-q}z")
            elif r % 2 == 0 or c % 2 == 0:
                demi.append(f"M{c * q} {y + r * q}h{q}v{q}h{-q}z")
    return f'<path d="{"".join(plein)}" fill="{color}"/><path d="{"".join(demi)}" fill="{color}" fill-opacity="0.38"/>'


def entete(nom_style, st, face):
    cx, sur, clair = W / 2, SURTITRE[face], st["titre"]
    sous = st["encre"]
    if st["tete"] == "cadre":
        deco = (f'<rect x="80" y="80" width="{W - 160}" height="{H - 160}" fill="none" stroke="{st["titre"]}" stroke-width="10"/>'
                f'<rect x="112" y="112" width="{W - 224}" height="{H - 224}" fill="none" stroke="{st["deco"]}" stroke-width="4"/>')
    elif st["tete"] == "vichy":
        deco = vichy(0, st["deco"]) + vichy(H - 135, st["deco"])
    else:   # vagues : bandeau chocolat ondulé en haut, vague en bas, liseré caramel
        deco = (f'<path d="M0 0H{W}V560C2450 700 2000 470 1485 560C970 650 480 480 0 600Z" fill="{C["chocolat"]}"/>'
                f'<path d="M{W} 600C2450 740 2000 510 1485 600C970 690 480 520 0 640" fill="none" stroke="{C["caramel"]}" stroke-width="14"/>'
                f'<path d="M0 {H}H{W}V{H - 150}C2400 {H - 60} 1900 {H - 230} 1485 {H - 150}C1000 {H - 70} 500 {H - 220} 0 {H - 120}Z" fill="{C["chocolat"]}"/>'
                f'<path d="M{W} {H - 190}C2400 {H - 100} 1900 {H - 270} 1485 {H - 190}C1000 {H - 110} 500 {H - 260} 0 {H - 160}" fill="none" '
                f'stroke="{C["caramel"]}" stroke-width="12"/>')
        clair = sous = C["creme"]
        return (deco + logo(st["marge"], 110, 370) + t(cx + 190, 345, sur, 250, clair, IMPACT, anchor="middle", spacing=8)
                + t(cx + 190, 450, "Maison fondée en 1938 · Sur place", 66, sous, HEROICA, gras=True, italic=True, anchor="middle"))
    return (deco + logo(st["marge"], 205, 370)
            + t(cx + 190, 440, sur, 250, clair, IMPACT, anchor="middle", spacing=8)
            + t(cx + 190, 545, "Maison fondée en 1938 · Sur place", 66, sous, HEROICA, gras=True, italic=True, anchor="middle"))


YBAS = H - 400


def corps_max(st):
    s = 70.0
    while max(colonnes(st, RECTO, s)[1], colonnes(st, VERSO, s)[1]) > YBAS:
        s -= 0.5
    return s


def carte(nom_style):
    st = STYLES[nom_style]
    s = corps_max(st)
    faces = []
    for i, (face, sections) in enumerate((("RECTO", RECTO), ("VERSO", VERSO))):
        k = [1.0, 1.0]
        for c in (0, 1):                                   # on aère chaque colonne jusqu'à toucher le bas
            while k[c] < 2.6:
                k[c] += 0.02
                if colonnes(st, sections, s, k)[2][c] > YBAS:
                    k[c] -= 0.02
                    break
        g, _, _ = colonnes(st, sections, s, k)
        m = "".join(t(W / 2, H - 250 - 44 * (len(MENTIONS[face]) - 1 - j), x.upper() if st["centre"] else x, 32, st["encre"],
                      MONO if st["centre"] else HEROICA, gras=True, italic=not st["centre"], anchor="middle")
                    for j, x in enumerate(MENTIONS[face]))
        tr = f' transform="translate({W + ECART} 0)"' if i else ""
        faces.append(f'<g id="{face}"{tr}><g id="{face}_FOND"><rect width="{W}" height="{H}" fill="{st["fond"]}"/></g>'
                     f'<g id="{face}_ENTETE">{entete(nom_style, st, face)}</g><g id="{face}_CARTE">{g}</g><g id="{face}_MENTIONS">{m}</g></g>')
    faces.append(f'<g id="PLANS_DE_TRAVAIL"><rect id="plan-recto" width="{W}" height="{H}" fill="none"/>'
                 f'<rect id="plan-verso" x="{W + ECART}" width="{W}" height="{H}" fill="none"/></g>')
    return svg(2 * W + ECART, H, "\n".join(faces), f"Galzin - Carte sur place recto verso ({nom_style})"), s


def en_a4(svg_a3):
    """Même carte réduite au format A4 (70,7 %) : 2 faces de 210 x 297 mm côte à côte."""
    k = 2100 / W
    tete, reste = svg_a3.split("</defs>", 1)
    corps = reste.rsplit("</svg>", 1)[0]
    tete = re.sub(r'width="[\d.]+mm" height="[\d.]+mm" viewBox="[^"]+"',
                  f'width="{(2 * W + ECART) * k / 10:.1f}mm" height="297mm" viewBox="0 0 {(2 * W + ECART) * k:.1f} 2970"', tete)
    return f'{tete}</defs>\n<g id="CARTE_A4" transform="scale({k:.5f})">{corps}</g>\n</svg>\n'


if __name__ == "__main__":
    for n in STYLES:
        out, s = carte(n)
        (HERE / f"galzin-carte-{n}.svg").write_text(out, encoding="utf-8")
        if n == "bistrot-chocolat":
            (HERE / f"galzin-carte-{n}-A4.svg").write_text(en_a4(out), encoding="utf-8")
        print(f"{n} : noms {s * 0.2835:.1f} pt, descriptions {s * STYLES[n]['rd'] * 0.2835:.1f} pt")

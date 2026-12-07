"""Carte Galzin « sur place » recto verso dans le style bouillon : bandes hachurées, titres condensés,
lignes centrées façon machine à écrire, prix en couleur, petits articles enchaînés sur une même ligne.

Usage : python3 build.py  ->  galzin-carte-bouillon-<theme>.svg
  Un seul SVG par thème : RECTO (à manger) et VERSO (boissons) côte à côte, format A3 (1 unité = 0,1 mm).
  Calque PLANS_DE_TRAVAIL : 2 rectangles A3 à convertir en plans de travail dans Illustrator.
Polices : Impact (titres) + Courier New (lignes) ; l'aperçu remplace par Anton + Courier Prime.
"""
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, svg, text  # noqa: E402

W, H, ECART = 2970, 4200, 300          # A3, écart entre les deux faces
MARGE = 190
MONO = "Courier New"
NB = " "
THEMES = {
    "chocolat": dict(fond=C["creme"], encre=C["chocolat_fonce"], doux="#6B4A35", titre=C["chocolat"], prix="#E30F20", hachure=C["caramel"], ombre="#D9B48F"),
    "rouge":    dict(fond="#FFFDF9", encre="#2A2422", doux="#4A423E", titre="#E30F20", prix="#E30F20", hachure="#E30F20", ombre="#F4A9AE"),
}


# ---------------------------------------------------------------- contenu --------------------
def it(nom, desc=None, prix=None, *suite):
    """Article : nom (gras), description (maigre), prix (couleur), puis paires (libellé, prix) en plus."""
    seg = [("b", nom)]
    if desc:
        seg.append(("r", desc))
    if prix:
        seg.append(("p", prix))
    for lib, px in suite:
        seg += [("r", lib), ("p", px)]
    return seg


def note(t):
    return [("n", t)]


def sous(t):
    return [("s", t)]


RECTO = [
    ("ENTRÉES", False, [
        it("Tielle maison Galzin,", "recette sétoise, salade verte", "5,00"),
        it("Assiette de charcuterie,", "coppa, jambon blanc, jambon cru de l'Aveyron, tomates, cornichons, salade verte", "5,50"),
        it("Assiette de crudités,", "salade verte, tomates, carottes râpées, concombre, champignons frais, oignons rouges, croûtons maison", "5,00"),
        it("Farçou aveyronnais et sa salade verte,", "farçou maison (galette de légumes, viande de porc, ail, sel, poivre), petits lardons, salade verte", "5,00"),
        it("Entrée du moment,", "sélection d'un de nos produits traiteur, proposition du jour et son accompagnement (salade verte, légumes frais, vinaigrette maison)", "5,00"),
        it("Assiette de frites", None, "3,50"),
    ]),
    ("SALADES REPAS", False, [
        it("Salade aveyronnaise,", "salade verte, tomates, jambon cru de l'Aveyron, roquefort des Fleurines, cerneaux de noix, croûtons maison", "12,90"),
        it("Salade César,", "salade verte, poulet crispy, sauce césar, croûtons maison, tomates cerises, grana padano, œuf dur", "12,90"),
        it("Salade landaise,", "salade verte, champignons frais, gésiers, magret fumé, tomates cerises, oignons croustillants", "13,90"),
    ]),
    ("PLATS", False, [
        it("Pomme de terre savoyarde,", "pomme de terre au four, fromage à raclette, coppa, jambon blanc, jambon cru, cornichon, salade verte", "13,70"),
        it("Pièce du boucher, frites,", "pièce de bœuf (voir suggestion du jour), frites du chef", "15,90"),
        note("Entrecôte : supplément 6,00, selon arrivage. Sauce roquefort, échalotes ou poivre : supplément 1,00"),
        it("Camembert braisé,", "camembert entier, coppa, jambon blanc, jambon cru de l'Aveyron, salade verte et sa vinaigrette maison", "13,70"),
        it("Burger maison Galzin,", "pain burger maison, steak haché de bœuf (120-150 g), fromage à raclette, bacon grillé, salade, tomate, oignons rouges et sa sauce burger, frites du chef et salade verte", "14,90"),
        it("Burger Crousty et sa salade verte,", "pain burger maison, poulet crispy, fromage cheddar, salade, tomate, oignons rouges, sauce burger", "14,50"),
        it("Tartare de bœuf,", "viande Aubrac hachée au couteau (180 g), câpres, oignons rouges, pesto, grana padano, sauce anglaise (Worcestershire), frites du chef et salade verte", "15,90"),
        it("Risotto de légumes,", "risotto du chef, déglacé au vin blanc et ses petits légumes de saison", "13,70"),
        note("Le saviez-vous ? Nous proposons également notre plat du jour et nos burgers à emporter"),
    ]),
    ("PIZZAS 32 CM", False, [
        sous("Sauce tomate"),
        it("Margherita,", "emmental, mozzarella, olives", "9,50"),
        it("Romaine,", "emmental, mozzarella, jambon blanc, olives", "10,90"),
        it("Reine,", "emmental, mozzarella, jambon, champignons, olives", "11,50"),
        it("Végétarienne,", "emmental, mozzarella, champignons, tomates séchées, oignons, poivrons, olives", "11,50"),
        it("4 fromages,", "emmental, mozzarella, roquefort, chèvre, olives", "12,50"),
        it("Bolognaise,", "emmental, mozzarella, viande hachée, oignons, olives", "12,50"),
        it("Poulet,", "emmental, mozzarella, poulet, pommes de terre, oignons, ketchup, olives", "13,00"),
        it("Poulet basquaise,", "emmental, mozzarella, poulet, oignons, poivrons, olives", "13,00"),
        sous("Sauce barbecue"),
        it("Carnivore,", "emmental, mozzarella, poulet, viande hachée, olives", "13,50"),
        sous("Sauce crème fraîche"),
        it("Alsacienne,", "emmental, mozzarella, lardons, oignons, olives", "11,50"),
        it("Crémière,", "emmental, mozzarella, jambon blanc, olives", "11,50"),
        it("Chèvre miel,", "emmental, mozzarella, chèvre, miel", "12,00"),
        it("Indienne,", "emmental, mozzarella, poulet, oignons, curry, olives", "12,50"),
        it("Kebab,", "emmental, mozzarella, poulet kebab, olives", "12,50"),
        it("Tartiflette,", "emmental, mozzarella, lardons, pommes de terre, oignons, reblochon, olives", "13,00"),
        note("Ingrédient supplémentaire 1,00"),
    ]),
    ("MENUS PITCHOU", False, [
        it("Menu Pitchou 1,", "jambon blanc + frites du chef ou salade verte + sirop à l'eau", "7,50"),
        it("Menu Pitchou 2,", "tender de poulet + frites du chef ou salade verte + sirop à l'eau", "8,50"),
    ]),
    ("DESSERTS", True, [
        it("Pâtisserie individuelle du moment", None, "4,50"),
        it("Mousse au chocolat maison", None, "4,50"),
        it("Crème brûlée", None, "4,50"),
        it("Panna cotta fruits rouges", None, "4,50"),
    ]),
]

VERSO = [
    ("BOISSONS CHAUDES", True, [
        it("Café", None, "1,50"), it("Déca", None, "1,50"), it("Café noisette", None, "1,60"), it("Café double", None, "2,40"),
        it("Déca double", None, "2,40"), it("Café crème", None, "2,70"), it("Petit chocolat", None, "2,20"),
        it("Grand chocolat", None, "2,70"), it("Cappuccino", None, "2,70"), it("Thé ou infusion", None, "2,70"),
    ]),
    ("VIENNOISERIES ET PETIT DÉJEUNER", True, [
        it("Croissant", None, "1,20"), it("Chocolatine", None, "1,30"), it("Pain aux raisins", None, "1,70"),
        it("Petit déjeuner,", "café + croissant ou chocolatine", "2,20"),
        it("Grand petit déjeuner,", "boisson chaude + croissant ou chocolatine + verre de jus d'orange", "5,50"),
    ]),
    ("BOISSONS FRAÎCHES", True, [
        it("Ice Tea, Coca-Cola, Coca Zéro, Fanta orange, Oasis tropical, Orangina", "33 cl", "2,00", ("50 cl", "2,70")),
        it("Maid orange", "33 cl", "2,00"), it("Capri-Sun multivitaminé", "25 cl", "1,60"), it("Red Bull", "25 cl", "3,00"),
        it("Jus d'orange frais", None, "3,50"),
    ]),
    ("LIMONADES ET JUS DE FRUITS ARTISANAUX", False, [
        it("Limonade citron La Templière", None, "3,00"),
        it("Jus de fruits « Pressoir de Provence » 25 cl,", "nectar poire, orange carotte, pomme ou ananas goyave", "3,80"),
        it("Grenade bio « Pressoir de Provence » 25 cl", None, "3,90"),
    ]),
    ("EAUX MINÉRALES ET SIROPS", True, [
        it("Vittel, bouteille en verre", "1 L", "4,50", ("50 cl", "2,90")),
        it("Evian, bouteille en verre", "1 L", "4,50"),
        it("San Pellegrino, bouteille en verre", "1 L", "4,50", ("50 cl", "2,90")),
        it("Sirop à l'eau,", "fraise, menthe, grenadine ou citron", "2,30"),
    ]),
    ("APÉRITIFS", True, [
        it("Martini Rosso", "5 cl", "4,50"), it("Martini Bianco", "5 cl", "4,50"), it("Pastis 51", "2 cl", "3,50"), it("Ricard", "2 cl", "3,50"),
        it("Gentiane de Cette 5 cl,", "servie fraîche, merveilleux prélude à un repas gourmand", "4,50"),
        it("Anis Cristal 2 cl,", "anisette de la célèbre recette de Manuel Liminanas", "4,00"),
        it("Anis Cristal N.A. 2 cl,", "anisette sans alcool", "4,50"),
    ]),
    ("BIÈRES", True, [
        it("Pression 25 cl,", "blanche, ambrée ou blonde", "4,00"), it("Monaco", None, "4,50"), it("Panaché", None, "4,00"),
        it("La Templière, bière de légende,", "blanche, ambrée ou blonde", "4,50"),
    ]),
    ("COCKTAILS", False, [
        it("Lillet rosé tonic,", "cocktail du bassin d'Arcachon", "8,50"),
        it("Spritz original,", "Aperol, vin mousseux, tranche de citron", "8,50"),
        it("Spritz sétois,", "gentiane de Cette, vin mousseux", "8,50"),
    ]),
    ("COCKTAILS SANS ALCOOL", True, [
        it("Gin tonic Sober 0°", None, "8,50"), it("Rhum 0° coca", None, "8,50"),
        it("Whisky 0° orange ou coca", None, "8,50"), it("Virgin mojito menthe fraîche", None, "8,50"),
    ]),
    ("DIGESTIFS", False, [
        it("Diplomatico Réserve 4 cl,", "notes d'orange, caramel anglais, réglisse", "8,00"),
        it("Rhum Don Papa Baroko 4 cl,", "notes de fruits confits", "8,00"),
        it("Rhum Eminente Réserve 7 ans 4 cl,", "rhum de Cuba, notes de café, chocolat", "9,50"),
        it("Ballantine's Finest 4 cl", None, "5,50"),
        it("Gin Belle Rive méditerranéen 4 cl,", "gin français, palette aromatique délicieusement subtile", "7,50"),
        it("Gin Tanqueray N° Ten 4 cl,", "le seul gin élaboré avec des fruits frais", "8,00"),
        it("Loco Loco 5 cl, liqueurs made in Occitanie,", "menthe folle, pêche, pomme ou vert givré (citron givré)", "4,50"),
    ]),
    ("CHAMPAGNE ET VINS", False, [
        it("Champagne Piper-Heidsieck,", "la bouteille de 75 cl avec accompagnement", "95,00"),
        it("Verre de vin de la région à l'honneur", None, "3,50"),
        note("Demandez notre carte des vins"),
    ]),
]

MENTIONS_RECTO = ["PRIX NETS EN EUROS TTC, SERVICE COMPRIS.", "LISTE DES ALLERGÈNES DISPONIBLE SUR DEMANDE.", "CARTE SERVIE SUR PLACE."]
MENTIONS_VERSO = ["L'ABUS D'ALCOOL EST DANGEREUX POUR LA SANTÉ, À CONSOMMER AVEC MODÉRATION.", "PRIX NETS EN EUROS TTC, SERVICE COMPRIS."]


# ---------------------------------------------------------------- mise en page ---------------
def mots(article):
    """Article -> liste de (style, mot) ; le prix reste collé au mot qui le précède."""
    out = []
    for st, t in article:
        for m in t.upper().split():
            out.append([st, m])
    res = []
    for st, m in out:
        if st == "p" and res:
            res[-1].append((st, m))
        else:
            res.append([(st, m)])
    return res            # liste de « blocs insécables », chacun = [(style, mot), ...]


def larg(bloc):
    return sum(len(m) for _, m in bloc) + (len(bloc) - 1) * 2


def lignes_article(article, n):
    """Coupe un article en lignes équilibrées d'au plus n caractères."""
    blocs = mots(article)
    total = sum(larg(b) for b in blocs) + len(blocs) - 1
    nl = -(-total // n)
    while True:
        cible = min(n, -(-total // nl) + 6)
        L, cur, w = [], [], 0
        for b in blocs:
            lw = larg(b)
            if cur and w + 1 + lw > cible:
                L.append(cur); cur, w = [], 0
            w += lw + (1 if cur else 0)
            cur.append(b)
        L.append(cur)
        if len(L) <= nl or cible >= n:
            return L
        nl += 1


def lignes_section(articles, n, serre):
    """Renvoie des lignes ; chaque ligne = liste d'articles partiels (liste de blocs)."""
    out, cur, w = [], [], 0
    for a in articles:
        special = a[0][0] in ("n", "s")
        ls = lignes_article(a, n)
        if serre and not special and len(ls) == 1:
            lw = sum(larg(b) for b in ls[0]) + len(ls[0]) - 1
            if cur and w + 4 + lw > n:
                out.append(cur); cur, w = [], 0
            w += lw + (4 if cur else 0)
            cur.append(ls[0])
            continue
        if cur:
            out.append(cur); cur, w = [], 0
        out += [[l] for l in ls]
    if cur:
        out.append(cur)
    return out


def rendu_ligne(x, y, ligne, s, t):
    style = {"b": (t["encre"], True), "r": (t["doux"], False), "p": (t["prix"], True), "n": (t["titre"], True), "s": (t["titre"], True)}
    runs = []
    for i, art in enumerate(ligne):
        if i:
            runs.append(("r", NB * 4))
        for j, bloc in enumerate(art):
            if j:
                runs.append((bloc[0][0], NB * (3 if art[j - 1][-1][0] == "p" else 1)))
            for k, (st, m) in enumerate(bloc):
                runs.append((st, (NB * 2 if k else "") + m))
    sp = ""
    for st, m in runs:
        col, gras = style[st]
        sp += f'<tspan fill="{col}"' + (' font-weight="bold"' if gras else "") + f'>{escape(m, quote=False)}</tspan>'
    return (f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" font-family="{MONO}" font-size="{s:.1f}" '
            f'xml:space="preserve">{sp}</text>')


def corps(sections, s, k, t, y0, rendre=True):
    """Pose les sections à partir de y0 ; renvoie (svg, y final)."""
    n = int((W - 2 * MARGE) / (0.6 * s))
    pas, L, y = s * 1.36, [], y0
    for titre, serre, articles in sections:
        y += s * 3.9 * k
        L.append(text(W / 2, y, titre, s * 2.9, t["titre"], spacing=3))
        y += s * 0.55 * k
        for ligne in lignes_section(articles, n, serre):
            st = ligne[0][0][0][0]
            y += pas * (1 + (k - 1) * 0.5) + (s * 0.5 if st == "s" else 0)
            L.append(rendu_ligne(W / 2, y, ligne, s, t))
    return "\n".join(L), y


def hachures(y, h, color, id):
    pas, d, x = 17, [], -h
    while x < W:
        x1, y1, x2, y2 = x, y + h, x + h, y            # segment à 45°, rogné aux bords de la page
        if x1 < 0:
            y1 += x1; x1 = 0
        if x2 > W:
            y2 += x2 - W; x2 = W
        d.append(f"M{x1} {y1}L{x2} {y2}")
        x += pas
    return f'<path id="{id}" d="{"".join(d)}" fill="none" stroke="{color}" stroke-width="6"/>'


def face(nom, sections, mentions, surtitre, t, s, k):
    cx = W / 2
    L = [f'<g id="{nom}_FOND"><rect width="{W}" height="{H}" fill="{t["fond"]}"/></g>',
         f'<g id="{nom}_HACHURES">' + hachures(95, 130, t["hachure"], f"{nom}-bande-haut") + hachures(H - 225, 130, t["hachure"], f"{nom}-bande-bas") + '</g>',
         f'<g id="{nom}_ENTETE">'
         + text(cx, 392, surtitre, 92, t["titre"], spacing=7)
         + f'<g transform="rotate(-4 {cx} 660)">' + text(cx + 12, 754, "GALZIN", 340, t["ombre"], spacing=12)
         + text(cx, 740, "GALZIN", 340, t["titre"], spacing=12) + '</g>'
         + text(cx, 895, "MAISON FONDÉE EN 1938", 72, t["titre"], spacing=6) + '</g>']
    c, _ = corps(sections, s, k, t, Y0)
    L.append(f'<g id="{nom}_CARTE">{c}</g>')
    m = "".join(f'<text x="{cx:.0f}" y="{H - 290 - 40 * (len(mentions) - 1 - i):.0f}" text-anchor="middle" font-family="{MONO}" '
                f'font-size="27" font-weight="bold" fill="{t["encre"]}">{escape(x, quote=False)}</text>' for i, x in enumerate(mentions))
    L.append(f'<g id="{nom}_MENTIONS">{m}</g>')
    return "\n".join(L)


Y0, YMAX = 915, H - 440


def ajuste(sections):
    """Plus grand corps de texte qui tient dans la hauteur."""
    s = 46.0
    while corps(sections, s, 1, THEMES["chocolat"], Y0)[1] > YMAX:
        s -= 0.25
    return s


def carte(theme):
    t = THEMES[theme]
    s = min(ajuste(RECTO), ajuste(VERSO))
    ks = []
    for sec in (RECTO, VERSO):                      # même corps des deux côtés ; on aère la face la moins chargée
        k = 1.0
        while k < 1.8 and corps(sec, s, k + 0.02, t, Y0)[1] <= YMAX:
            k += 0.02
        ks.append(k)
    body = (f'<g id="RECTO">{face("RECTO", RECTO, MENTIONS_RECTO, "LA CARTE", t, s, ks[0])}</g>\n'
            f'<g id="VERSO" transform="translate({W + ECART} 0)">{face("VERSO", VERSO, MENTIONS_VERSO, "LES BOISSONS", t, s, ks[1])}</g>\n'
            f'<g id="PLANS_DE_TRAVAIL"><rect id="plan-recto" width="{W}" height="{H}" fill="none"/>'
            f'<rect id="plan-verso" x="{W + ECART}" width="{W}" height="{H}" fill="none"/></g>')
    return svg(2 * W + ECART, H, body, f"Galzin - Carte sur place recto verso (style bouillon, {theme})"), s, ks


if __name__ == "__main__":
    for th in THEMES:
        out, s, ks = carte(th)
        (HERE / f"galzin-carte-bouillon-{th}.svg").write_text(out, encoding="utf-8")
    print(f"corps {s} (= {s * 0.2835:.1f} pt), aération recto/verso {ks}")

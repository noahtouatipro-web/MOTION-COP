"""Déclinaison Victoire des visuels Épiphanie : mêmes mises en page que Galzin, logo et couleurs Victoire.
Part des SVG Galzin déjà validés (lancer build.py, build_creatif.py et build_a0.py avant) et ne change que :
le logo, la palette et les mentions « Galzin ». Réglages dans victoire/victoire.json.
Usage : python3 build_victoire.py [fichier.json]"""
import base64, io, json, re, sys
from pathlib import Path
from PIL import Image
HERE = Path(__file__).parent

# couleurs Galzin présentes dans les SVG -> clé de la palette Victoire
ROLES = {"fonce": ["#351F17", "#422918", "#3A2213", "#4A2A1C"], "fonce_chaud": ["#7A4426"], "fonce_motif": ["#5A3423"],
         "clair": ["#FDE9D4", "#FFEFE0"], "clair_accent": ["#FDEABD", "#F2D8BC"],
         "accent_fonce": ["#8A4A1C", "#AE5828", "#C27A3D"], "accent_clair": ["#F1C680", "#D89D58", "#EDB868"]}

def logo_victoire(m, chemin):
    """Remplace l'image du logo Galzin par le logo Victoire, centré dans la même case, proportions gardées."""
    x, y, w, h = (float(re.search(rf' {k}="([-\d.]+)"', m.group(0)).group(1)) for k in ("x", "y", "width", "height"))
    im = Image.open(chemin).convert("RGBA")
    k = min(w / im.width, h / im.height)
    nw, nh = im.width * k, im.height * k
    im.thumbnail((1600, 1600))
    buf = io.BytesIO(); im.save(buf, "PNG", optimize=True)
    return (f'<image id="victoire-logo" x="{x + (w - nw) / 2:.0f}" y="{y + (h - nh) / 2:.0f}" width="{nw:.0f}" height="{nh:.0f}" '
            f'xlink:href="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}"/>')

def decliner(svg, cfg, racine):
    manque = [k for k in ("fonce", "clair") if not cfg.get(k)]
    if manque:
        sys.exit("Couleurs Victoire à renseigner dans le JSON : " + ", ".join(manque))
    logo = racine / cfg["logo"]
    if not logo.exists():
        sys.exit(f"Logo Victoire introuvable : {logo}")
    svg, n = re.subn(r'<image id="galzin-logo"[^>]*/>', lambda m: logo_victoire(m, logo), svg)
    assert n == 1, "logo Galzin non trouvé dans le SVG"
    morceaux = re.split(r'(base64,[A-Za-z0-9+/=]+)', svg)          # ne jamais toucher aux photos
    for i in range(0, len(morceaux), 2):
        for role, anciennes in ROLES.items():
            for a in anciennes if cfg.get(role) else ():   # rôle non renseigné : on garde la teinte Galzin
                morceaux[i] = re.sub(a, cfg[role].upper(), morceaux[i], flags=re.I)
        for a, b in cfg.get("textes", {}).items():
            morceaux[i] = morceaux[i].replace(a, b)
    return "".join(morceaux)

if __name__ == "__main__":
    fichier = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "victoire/victoire.json"
    cfg = json.loads(fichier.read_text(encoding="utf-8"))
    sortie = HERE / "victoire"
    for src in sorted(HERE.glob("galzin-*.svg")):
        dst = sortie / src.name.replace("galzin-", "victoire-", 1)
        dst.write_text(decliner(src.read_text(encoding="utf-8"), cfg, HERE), encoding="utf-8"); print(dst.name)

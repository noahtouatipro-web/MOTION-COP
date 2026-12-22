# Découpe du visuel ODP en calques

Le visuel officiel de l'opération (`reference/gabarit-odp-1400.png`) est découpé en calques pour l'animation :
fond nettoyé (prolongé à droite), couronne, pompier, boulangère, étiquette et les six lignes de texte.

```bash
python3 outils/seg.py reference/gabarit-odp-1400.png /tmp/odp        # masques + image de contrôle
python3 outils/calques.py reference/gabarit-odp-1400.png /tmp/odp assets/img   # calques odp-*.png + boites.json
```

Dépendances : `numpy`, `opencv-python-headless`, `scipy`. Les positions des calques (`boites.json`) sont reportées
dans le CSS de `index.html` (`#couronne-g`, `#pompier`, `#boulangere`, `#etiquette`, `#l1` … `#l6`).

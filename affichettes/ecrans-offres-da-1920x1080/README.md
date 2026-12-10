# Écrans « offres » Galzin — nouvelle DA (1920 × 1080 px)

Les 6 panneaux d'offres des écrans boutique, repris dans la charte Galzin (skill `galzin-da`) :
Impact + Eroika Slab, chocolat / crème / sable / cuivre, vagues, logo rond, ovales de prix cuivrés.
Mêmes informations que les panneaux d'origine (`../ecrans-offres-1920x1080/reference/`), tarifs 2026.

| Fichier | Contenu |
|---|---|
| `galzin-offre-da-1-cafe-petit-dejeuner.svg` | Carte des cafés + petit déjeuner 2,60 € |
| `galzin-offre-da-2-croissant-chocolatine-par-4.svg` | Croissant / chocolatine par 4 (3+1) |
| `galzin-offre-da-3-prix-garantis-patisseries.svg` | Prix garantis : 3 pâtisseries 10,90 € |
| `galzin-offre-da-4-prix-garantis-produits-traiteur.svg` | Prix garantis : 3 produits traiteur 9,90 € |
| `galzin-offre-da-5-prix-garantis-viennoiseries.svg` | Prix garantis : 3 viennoiseries 6,50 € |
| `galzin-offre-da-6-lot-8-viennoiseries.svg` | 4 croissants + 4 chocolatines 7,60 € |

- Un SVG par panneau, plan de travail 1920 × 1080 px, tous les textes sont de vrais textes
  (Impact, Eroika Slab Bold / Bold Italic), calques `FOND`, `VAGUES`, `PHOTOS`, `TEXTES`, `PRIX`, `LOGO_MENTIONS`.
- Pour changer un prix : modifier `PRIX` en haut de `build.py` puis `python3 build.py`, ou éditer le texte dans Illustrator.
- `apercus/` : aperçus JPG (polices de remplacement, le rendu exact se voit dans Illustrator avec Impact et Eroika Slab).
- La version fidèle à l'ancienne DA reste dans `../ecrans-offres-1920x1080/`.

À vérifier : 3 pâtisseries à 10,90 € (colonne « En lot » de l'Excel), prix à la pièce 0,94 € / 1,09 € (arrondis de
3,75 € / 4 et 4,35 € / 4), petit déjeuner à 2,60 € (colonne « NOUVEAUX TARIFS »).

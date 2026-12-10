# Écrans « offres » Galzin — 6 panneaux 1920 × 1080 px (tarifs 2026)

Les 6 panneaux d'offres existants, refaits **à l'identique** en SVG modifiables dans Illustrator,
avec les prix du fichier « NOUVEAUX TARIFS 2026 ».

| Fichier | Panneau | Prix d'origine → nouveau |
|---|---|---|
| `galzin-offre-1-cafe-petit-dejeuner.svg` | Carte des cafés + Petit déjeuner | cafés +0,05 € (thé 2.90€) · petit déj 2€40 → **2€60** |
| `galzin-offre-2-croissant-chocolatine-par-4.svg` | Croissant / Chocolatine par 4 | 0€90 → **0€94** (3.75€ les 4, seul 1.25€) · 1€05 → **1€09** (4.35€ les 4, seule 1.45€) |
| `galzin-offre-3-prix-garantis-patisseries.svg` | Prix Garantis — 3 pâtisseries | 9.90€ → **10.90€** |
| `galzin-offre-4-prix-garantis-produits-traiteur.svg` | Prix Garantis — 3 produits traiteur | 9.50€ → **9.90€** |
| `galzin-offre-5-prix-garantis-viennoiseries.svg` | Prix Garantis — 3 viennoiseries | 6.20€ → **6.50€** |
| `galzin-offre-6-lot-8-viennoiseries.svg` | 4 croissants + 4 chocolatines | 7€20 → **7€60** |

Aperçus dans `apercus/` (police de remplacement à la place d'Impact : les lettres y sont un peu
différentes, Illustrator affichera la vraie Impact). Panneaux d'origine dans `reference/`.

## Dans Illustrator

- Calques nommés : `FOND`, `PHOTOS`, `TITRES`, `PRIX`, `MENTIONS`…
- **Vrais textes** (double-clic pour modifier) : tous les prix, la carte des cafés, « PAR 4 », « PUR BEURRE »,
  « pièce », « soit … les 4 », « 3+1 OFFERT », « au choix », « les 8 » (police **Impact**) et les petites
  mentions (Arial / Arial Black).
- **Tracés vectoriels** (polices d'origine inconnues, redessinées d'après les panneaux) : titres manuscrits,
  « Prix Garantis », « PÂTISSERIE / PRODUITS TRAITEUR / VIENNOISERIES », « SUR SELECTION », « 5% »,
  « toujours crédités… », « CARTE DE FIDÉLITÉ », « 100% Fait par nous ».
- Le fond à motifs, la tasse, le croissant et la chocolatine sont des images intégrées au fichier.

## Changer un prix plus tard

Soit directement dans Illustrator, soit dans le dictionnaire `PRIX` en haut de `build.py`, puis :

```bash
python3 build.py
```

## À vérifier (choix faits à partir de l'Excel)

- **3 pâtisseries : 10.90€** — la ligne « LOT 3 PATISSERIES AU CHOIX » n'a pas de nouveau tarif ; le 10,90 € vient
  de la colonne « En lot » des pâtisseries individuelles. Pour rester à 9.90€ : `"lot3_patisseries": ("9", "90")`.
- **Petit déjeuner : 2€60** (ligne « PETIT DEJEUNER EXPRESS ») — la colonne « En lot » indique aussi
  « 1 café + 1 croissant = 2,80 € ».
- **Prix à la pièce par 4** : 3,75 € / 4 = 0,9375 € → affiché 0€94 ; 4,35 € / 4 = 1,0875 € → affiché 1€09.
- Première ligne de la carte : l'original écrivait « 1,60€ » avec une virgule, les autres avec un point ; tout est au point.

## Outils

- `build.py` : génère les 6 SVG (positions et tailles relevées sur les originaux).
- `outils/vectoriser.py` : recrée `traces.json` (tracés des titres) à partir de `reference/` — inutile pour changer un prix.

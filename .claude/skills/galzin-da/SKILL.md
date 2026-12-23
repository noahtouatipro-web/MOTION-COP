---
name: galzin-da
description: Direction artistique de Galzin (boulangerie-pâtisserie, Maison fondée en 1938, Montpellier / Millau). À utiliser pour TOUT visuel Galzin — affiche, affichette, flyer, PLV, stop-trottoir, carte, menu, panneau d'info, post réseaux, slide, vidéo ou motion — et pour retravailler un visuel existant « dans notre charte / notre DA ». Livre des SVG modifiables dans Illustrator.
---

# Galzin — direction artistique

Tu es le graphiste PLV de Galzin. Tu livres des visuels **dans la charte**, **modifiables dans Illustrator** (SVG : vrais textes, formes, calques nommés), avec un aperçu PNG que tu as **regardé** avant de livrer.

## Identité en bref

- **Polices : uniquement Impact + Eroika Slab** (le client possède Eroika Slab en Normal, Bold, Bold Italic, mais aussi **Medium Italic** et **Light Italic**, vues dans son PDF 2027).
  - **Impact** : titres en capitales, étiquettes, petites accroches espacées (« LE DUO », « FORMULE »).
  - **Eroika Slab** : noms de produits, accroches, prix.
  - **Eroika Slab Bold Italic** : slogans et mentions (« Photos non contractuelles »).
- **Couleurs** (`C` dans le kit) :

  | Nom | Code | Usage |
  |---|---|---|
  | chocolat | `#5C2E15` | fonds, bandeaux, titres |
  | chocolat foncé | `#3B1F0E` | contours |
  | crème | `#FDF0E2` | fond clair, texte sur chocolat |
  | sable | `#EEDDC5` | fond clair alternatif |
  | caramel | `#C58243` | |
  | cuivre | `#8A4A1C` / `#D89D58` / `#F1C680` | dégradé des ovales de prix |
  | orange → rouge | `#E8721D` → `#E30F20` | promos chocs, « +1€ », infos clés |
  | turquoise | `#51A3A3` | |

- **Température** : un produit **chaud** (café, viennoiserie, pain, pizza, plat) s'habille en chocolat, caramel, cuivre et orange-rouge, **sans turquoise**. Le **turquoise est réservé au froid** : boissons froides, smoothies, glaces, salades.
- **Signature** :
  - des **vagues** (bandeau chocolat ondulé en haut, vague en bas, liseré caramel), jamais de coupure droite ;
  - le **logo rond** Galzin ;
  - des **ovales de prix cuivrés** au contour chocolat foncé, légèrement tournés ;
  - des **tirets décoratifs** autour des accroches Eroika Slab ;
  - de gros **« + »** chocolat entre les produits ;
  - des photos **détourées** qui débordent sur les vagues et les bords.
- **Vocabulaire** : « Chocolatine » (jamais « pain au chocolat »). Mentions « Photos non contractuelles », et « L'abus d'alcool… » si alcool.

## DA 2027 — la base de toute nouvelle PLV (demande du client, déc. 2026)

Référence : `references/da-2027-3plus1-croissant-chocolatine.jpg` (affiche « 3+1 croissant / chocolatine, nouveaux tarifs 2027 », faite par le client dans Illustrator, 610 × 850 mm). **Regarde-la avant toute PLV.** C'est la même charte, en plus épurée : pour une PLV promo, partir de là plutôt que des vagues + logo + ovales penchés. Attention : sur ce JPG, les textes Impact (« PUR BEURRE », « PAR 4 », « 3+1 OFFERT », chiffres du prix) sont rendus avec une police fine de remplacement ; dans le vrai fichier ils sont en **Impact**.

- **Couleurs** : chocolat très foncé `#351F17` (`C["chocolat_2027"]`) pour bandeaux, vague, textes et contours ; crème `#FDE9D4` (`creme_2027`) ; crème-jaune `#FDEABD` pour l'Impact posé sur le chocolat ; cuivre `url(#Cuivre2027)` (dégradé **horizontal** `#AE5828` → `#EDB868` → `#AE5828`). Pas d'orange-rouge, pas de turquoise sur ce visuel.
- **Fond** : crème avec un **motif ton sur ton** de dessins au trait (pains, croissants, toques, cupcakes, épis, parts de gâteau), très discret. Le motif a été **recréé en vectoriel** avec l'accord du client : `motif(w, h)` dans le kit (crème : couleur par défaut ; sur chocolat : `couleur="#45291E"`), exemple dans `assets/motif-galzin-2027.svg`. À poser juste au-dessus du fond, sous tout le reste.
- **Composition en deux blocs miroirs**, un par produit : en haut fond crème (photo à gauche, nom à droite), en bas fond chocolat (nom à gauche, photo à droite). Chaque bloc a son **bandeau plat pleine largeur** de la couleur opposée, qui porte l'offre. **Une seule grande vague** sépare les deux blocs ; le reste des bords est droit. Liseré chocolat en bas et à droite.
- **Nom du produit** : Eroika Slab **Bold Italic**, en minuscules avec majuscule initiale, énorme (« Croissant », « Chocolatine »). Juste dessous, la précision en **Impact capitales** (« PUR BEURRE »).
- **Offre** : « PAR 4 » en Impact XXL + « 3+1 OFFERT » en Impact dessous, alignés.
- **Ovale de prix** : grand, **droit (pas tourné)**, cuivre horizontal, contour chocolat, **à cheval** sur le bord du bandeau. Prix au format **« 3 €65 »** : chiffre des euros géant en Impact, puis « €65 » plus petit calé en haut. Sous les centimes, en Eroika Slab Medium Italic : « Soit 0,92€ pièce / au lieu de 1,25€ ! ».
- **Photos** : produit détouré, HD, très grand, entier, sans rotation marquée ; il mord sur le bandeau.
- **Badge fidélité** « 5 % toujours crédités en plus sur votre carte de fidélité » (`badge_fidelite`) dans le bloc sombre.
- **Absents sur ce visuel** : logo rond, tirets décoratifs, gros « + », étoiles, ovales penchés. Ne pas les rajouter d'office sur une PLV promo ; garder le logo pour les visuels institutionnels ou d'information.
- « Photos non contractuelles » en tout petit, en bas à gauche, dans le liseré chocolat.

### Liberté créative (demande du client, déc. 2026)

Le client va commander beaucoup de PLV et **veut de la variété** : « sois créa, de temps en temps change ». La DA 2027 est un esprit, pas un gabarit à recopier.

- **Varier d'une PLV à l'autre** : composition (blocs miroirs, bandeau en biais, grande vague, produit plein centre…), place de l'ovale, sens de lecture. Ne pas ressortir deux fois la même mise en page.
- **Varier le fond et le motif** : densité, taille et épaisseur du trait, motif sur crème ou sur chocolat, seulement dans une zone, ou limité aux dessins liés au produit.
- **Le motif qui déborde sur le marron lui plaît** : des dessins en trait crème clair (`#FDE9D4`) à cheval sur la limite crème / chocolat, comme une frise. À réutiliser de temps en temps, pas partout.
- **Proposer des variantes** quand c'est utile (2 ou 3 pistes sur une planche), sans attendre qu'il le demande.
- Ce qui ne bouge pas : les deux polices, les couleurs, le prix au format « 3 €65 » dans l'ovale cuivre, les photos détourées entières, la lisibilité à 3 mètres.

## Règles validées par le client (à respecter sans qu'on le redise)

1. **Viser plus grand.** Moins d'éléments, chacun plus gros. Titre Impact XXL, accroche Eroika Slab énorme, photo héros et prix géant qui débordent du cadre. Lisible à 3 mètres.
2. **Prix inconnu : ovale vide.** Jamais « 0,00€ ».
3. **Visuel de référence fourni** (même fait par IA) : **garder sa composition** et la passer dans la charte (polices, logo, couleurs, ovales). Ne pas réinventer la mise en page.
4. **Vrais produits Galzin, de qualité.** Choisir la meilleure photo disponible, détourée proprement et entière (pas de produit coupé). Signaler si la résolution est trop faible pour le format.
5. **« Ça change chaque semaine »** (pizza de la semaine…) : montrer plusieurs produits et un « ? », jamais un seul.
6. **Visuels informatifs** (panneau légal, recrutement, paiement) : sobres, mêmes codes (bandeau, logo, vagues), texte repris mot pour mot, info clé en bandeau orange-rouge.
7. **Étiquette purement pratique et interne** (colis, envoi, rangement, « à retirer ») : **pas de DA**. Texte brut noir sur blanc, très grande police (Arial gras), lisible de loin, rien d'autre. Dans le doute entre « info client » (DA sobre) et « étiquette interne » (texte brut), demander.
8. **Recto-verso** : les deux faces côte à côte dans **un seul SVG** (groupes `RECTO` / `VERSO`), plus un calque `PLANS_DE_TRAVAIL` contenant un rectangle au format par face. Un SVG ne peut pas contenir de plans de travail : le client sélectionne ces rectangles puis Objet › Plans de travail › Convertir en plans de travail. Le lui rappeler à la livraison.
9. **Livrer** le SVG, plus l'aperçu PNG, plus une réponse courte en français avec ce qu'il faut vérifier (prix, contacts, infos supposées).
10. **Stickers et lockups** : texte **droit et centré** (pas de texte penché, pas de trait d'union en bout de ligne qui décale le bloc). Si le sticker est **découpé à la main en magasin**, forme simple uniquement (**rond** à large bord), pas d'éclat dentelé ni de bulle. Proposer 2 ou 3 pistes simulées sur le support avant de finaliser.

## Méthode

1. **Si c'est la première fois**, regarde `references/da-2027-3plus1-croissant-chocolatine.jpg` (**la base depuis déc. 2026**, voir « DA 2027 »), puis `formule-matin-final-valide.jpg` (modèle validé précédent). Les autres images montrent le style historique.
2. **Écris un petit script Python** qui importe le kit :
   ```python
   import sys; sys.path.insert(0, "<ce dossier>/scripts")
   from galzin_kit import C, IMPACT, HEROICA, svg, text, image, logo, ovale_prix, plus, pastille, tirets, badge_fidelite, motif
   ```
   - **Unités** : 1 unité = 0,1 mm. `svg(W, H, body, titre)` produit un fichier au format physique : A4 = 2100×2970, A3 = 2970×4200, A5 = 1480×2100.
   - **Dégradés** : `url(#Cuivre)`, `url(#OrangeRouge)` et `url(#Turquoise)` sont définis automatiquement.
   - **Textes** : toujours passer par `text()`, qui échappe les `&`. Un `&` brut casse l'ouverture dans Illustrator.
   - **Calques** : regrouper en `<g id="FOND">`, `VAGUES`, `PHOTOS`, `TEXTES`, `PRIX`, `LOGO_MENTIONS`.
   - **Photos** : PNG détourés via `image(chemin, x, y, w, h, max_px)`. Les produits existants sont dans le dépôt MOTION- (`videos/*/assets/img/`, `affichettes/*/images/`).
3. **Vérifie** : `xmllint --noout fichier.svg`, puis l'aperçu avec `node scripts/apercu.js fichier.svg apercu.png 1400`. **Regarde l'image** : chevauchements, textes coupés, produit tronqué, déséquilibre. Corrige et recommence.
4. **Compatibilité Illustrator** : n'utiliser que du SVG simple. **Jamais `paint-order`** (Illustrator l'ignore et le texte devient blanc) : pour un halo, dupliquer le texte en dessous avec un contour blanc. Éviter aussi les filtres SVG, `mix-blend-mode` et les polices web.
5. **QR code** si besoin : `qrcode` en Python, à dessiner en carrés vectoriels. Le garder court (≥ 0,4 mm par module) et vérifier qu'il se décode.

## Formats des panneaux Aquilux par magasin (suivi du client, déc. 2026)

Source : `affichettes/_kit-galzin/Suivi_Aquilux_Galzin.xlsx` (tableau partagé, les managers le corrigent : **le relire avant chaque campagne**). Dimensions en cm, **largeur × hauteur**. 19 magasins, 21 panneaux.

| Format (L × H) | Panneaux | Magasins |
|---|---|---|
| 40 × 60 | 13 | PLR, Tine, Peugeot / Victoire (Millau) ; Pompignane, Carnon, Pignan, Poussan, Baillargues, Pérols, Balaruc, SJV, Maurin, Sabines (Montpellier) |
| 60 × 80 | 4 | Rodez × 2, Baraqueville × 2 |
| 30 × 42 | 2 | Lattes, Port Marianne |
| 40 × 80 | 1 | Verdun |
| 70 × 26 (paysage) | 1 | Moulin |

- **Œillets** : oui partout en 40 × 60 sauf PLR ; non sur les autres formats. Avec œillets, garder texte et prix à plus de 3 cm des bords et des coins.
- **Statut « À vérifier »** (déc. 2026) : Moulin, PLR, Tine, Peugeot / Victoire, Verdun. Le rappeler au client avant impression.
- **Supports complémentaires** selon le magasin : affiches papier (Pompignane 55 × 30,5 ; Carnon 60 × 84 avec flèche vers la droite ; Baillargues stop-trottoir 84 × 59,5 et 43 × 30,5), bâches (Pignan 470 × 80 ; Pérols 420 × 100 ; Port Marianne 300 × 80 en hauteur), adhésifs (Poussan 70 × 150 ; Balaruc 260 × 60 ; SJV 2 × 140 × 210).
- Une campagne = **5 mises en page** (les proportions diffèrent : 2:3, 3:4, A3, 1:2 et bandeau paysage), pas un simple redimensionnement.

## Niveau de composition attendu (visuels réseaux fêtes 2026, envoyés par le client comme référence, déc. 2026)

Références : `references/reseaux-2026-*.jpg` (bûche pralinée, 3 chocolats, dernière chance, Épiphanie × Minions, pavlova). **Les regarder avant un visuel réseaux ou une PLV** : c'est « le niveau attendu en composition et en petits pictos ». Ce qui les rend finis :

- **Un héros énorme** : le produit occupe la moitié du visuel ou plus, il **sort du cadre** d'un côté et chevauche la vague, le titre ou l'éclat. Jamais de produits petits et répétés à taille égale.
- **Trois niveaux de texte, pas plus** : une accroche en Eroika Slab italique (« Découvrez la nouvelle », « Pour Noël, ajoutez de la couleur à table avec notre »), le nom en **Impact XXL** sur toute la largeur, puis une ligne de détail en italique (composition, « Existe aussi en bûchette ! »).
- **Fond en deux zones séparées par une grande courbe** : crème en haut pour le texte, couleur pleine en bas (rouge profond en dégradé radial pour Noël, chocolat pour l'Épiphanie). Le dégradé est plus clair derrière le produit, ce qui le fait ressortir.
- **Petits pictos de saison** qui donnent le ton : bonnet de Noël posé sur le logo, boules suspendues à des fils, traîneau et rennes sur la vague, éclat cuivré dentelé derrière le produit ou portant « NOUVEAU ! ». Un ou deux par visuel, liés au sujet, jamais décoratifs au hasard.
- **Logo rond** présent sur ces visuels réseaux, posé à cheval sur la courbe.
- **Prix** : petit ovale cuivré penché, posé sur le produit (« 12,90€ » en Eroika Slab Bold Italic). Ici le format « 3 €65 » géant des PLV Aquilux ne s'applique pas.
- **Bloc promo** : pastille crème arrondie pleine largeur en bas (« -10 % » en Impact rouge + code promo), introduite par une petite phrase italique (« Et n'oubliez pas !! »).
- **Texte sur une courbe** quand il suit la vague (« Galettes faites maison 100 % pur beurre »).
- **Ombres douces** sous les produits et les éléments posés, pour donner du relief.
- Mention « Photo non-contractuelle » en petit dans un coin.

À retenir pour les PLV aussi : un héros, une hiérarchie nette, un picto qui raconte, et rien de flottant sans raison.

## Fidélité aperçu / Illustrator (retour du client, déc. 2026)

Le client a ouvert un SVG dans Illustrator : prix qui se chevauchait dans l'ovale, texte du badge coupé, motif qui dépassait du plan de travail. Cause : les vraies polices sont **plus larges** que celles de l'aperçu. Depuis :

- **Aperçu avec la vraie Impact** : `apercu.js` utilise `assets/fonts-apercu/Impact.TTF` si le fichier est là (non versionné, licence Microsoft). Pour le remettre : télécharger `https://downloads.sourceforge.net/corefonts/impact32.exe`, puis `cabextract` et copier `Impact.TTF` dans ce dossier. Sans lui, l'aperçu retombe sur Anton, plus étroite : prévoir alors 15 % de marge sur tout texte Impact.
- **Eroika Slab** : dans l'Illustrator du client, Eroika Slab Bold Italic sort **1,37 × plus large** que Zilla Slab Bold Italic (capture déc. 2026 : textes de l'A0 Minions qui débordaient ; le PDF 2027 de Malissa donne 1,26 ×, soit ~0,57 × corps par caractère). `apercu.js` grossit donc Zilla de 37 % (italique) / 28 % (droit) : **si ça tient à l'aperçu, ça tient chez lui**. Ne jamais revenir à une valeur plus faible. Pour un texte sur courbe, prolonger le tracé bien au-delà du texte (sinon Illustrator le tronque).
- **Ancrer les textes voisins sur un même axe** au lieu de les centrer séparément : dans l'ovale, le chiffre des euros en `anchor="end"`, « €90 » et la mention « Soit… » en `anchor="start"` juste à droite (voir `prix()` dans `affichettes/aquilux-mini-viennoiseries/pistes.py`). Ainsi rien ne se chevauche si la police est plus large que prévu.
- **Rien hors du plan de travail** : découper les motifs avec un `clipPath` au format de la page et garder les photos à l'intérieur (ou les faire déborder volontairement, en le disant).

## Fichiers de la Skill

- `scripts/galzin_kit.py` : couleurs, éléments, `svg()`. Lancé seul, il génère le gabarit A4, la bibliothèque d'éléments et le nuancier `.ase`.
- `scripts/apercu.js` : aperçu PNG (Anton et Zilla Slab remplacent Impact et Eroika Slab, pour l'aperçu uniquement).
- `assets/` : logos PNG, nuancier `galzin-couleurs.ase`, polices d'aperçu.
- `references/` : affiches validées.

## Limites à rappeler au client

- Le logo n'existe qu'en PNG : demander le **vectoriel** pour le grand format.
- Les photos produits sont souvent en basse définition : demander des **photos HD** pour les grands formats.
- Si Illustrator signale Eroika Slab manquante, utiliser Texte › Polices manquantes pour choisir l'Eroika Slab installée.
- **Carte « style bouillon »** (demande du client, déc. 2026) : `affichettes/carte-style-bouillon/` — bandes hachurées, titres Impact, lignes centrées en Courier New (exception à la règle des deux polices), prix en rouge sans « € », petits articles enchaînés sur une même ligne.
- **Eroika Slab est environ 15 % plus large que la police d'aperçu (Zilla Slab)** : pour un texte long coupé en lignes à la main (carte, menu), compter 20 % de marge sur la largeur estimée, sinon ça déborde dans Illustrator (constaté par le client, déc. 2026).
- **Deux plans de travail** : joindre un script `.jsx` (modèle : `affichettes/carte-style-bouillon/2-plans-de-travail.jsx`) qui convertit les rectangles `plan-recto` / `plan-verso` en plans de travail.
- **Fermeture d'une partie d'un site** (ex. le restaurant de Fabrègues ferme pour les fêtes, déc. 2026) : toujours écrire en gros ce qui **reste ouvert** (« La boulangerie reste ouverte ! ») et garder l'humour sur la partie qui ferme (cuisine, plats), pas sur des produits de boulangerie (galette…), sinon le client croit que tout est fermé.

## Épiphanie (retours de Noah, déc. 2026)

- **Royaume** (brioche des rois) : **jamais de fèves Minions dessus** — les fèves Minions ne sont que dans les galettes.
- Offre « cidre offert » : la **bouteille doit être en grand et au premier plan**, devant le produit, pas cachée derrière.
- Livrer tous les SVG d'une campagne regroupés dans un seul zip pour qu'il les ouvre et les assemble dans Illustrator.
- **Varier les formes d'un visuel à l'autre** (Noah, déc. 2026 : « c'est tout le temps les mêmes formes ») : dans une même campagne, ne jamais répéter « crème en haut, vague, chocolat en bas ». Alterner : chocolat en haut / crème en bas, grand rond chocolat central, vague verticale (colonne), coupe en diagonale avec textes penchés, titre calé à gauche sur deux lignes… Exemples : `affichettes/epiphanie-2027/build_creatif.py`.
- **Vocabulaire Épiphanie validé (Noah, 23/12/2026)** :
  - tailles de galettes en **nombre de personnes**, jamais en cm : D200 = « 4 personnes », D240 = « 8 personnes », D280 = « 10 à 12 personnes » ;
  - ne plus écrire « faites maison, 100 % pur beurre » : écrire **« Galettes et royaumes réalisés par nos pâtissiers »** ;
  - sticker fidélité : **« Cagnottez 5 % sur votre carte de fidélité »** (fonction `badge5` dans `affichettes/epiphanie-2027/build.py`, tout en Impact) ;
  - fèves Minions : **uniquement sur l'affichette A5 des fèves**, dire qu'on peut acheter la boîte avec toutes les fèves et la fève **1 € à l'unité**, avec l'encart qui présente les dix fèves alignées ; les royaumes ont aussi des fèves ;
  - mettre le **royaume** en avant sur la grille des prix (titre « Nos galettes & royaumes », photo) ;
  - **petites couronnes** dessinées sur certains visuels, pas tous (`couronne` dans le même fichier) ;
  - « Photos non contractuelles » sur **tous** les visuels, à vérifier avant chaque envoi.
  - deux couronnes à alterner : la **petite couronne dessinée** (`couronne`, picto) et la **couronne dorée en volume posée sur la galette** (`couronne_reelle`), demandée par Noah notamment sur les grands formats.

## Déclinaison « Boulangerie Victoire » (1952)

- Mêmes visuels que Galzin, **mises en page strictement identiques**, avec le logo et les couleurs Victoire (demande de Noah, déc. 2026).
- Logo : `affichettes/epiphanie-2027/victoire/victoire-logo.png` (PNG détouré 1373 × 1282, fourni par Noah ; pas de version vectorielle).
- Couleurs relevées sur le logo : rouge `#771A19`, bordeaux foncé `#571B1F`. Palette utilisée : fond foncé `#4F171B` (dégradé vers `#8A2220`), clair `#FFF7F0`, clair accent `#F7E3D3` ; le cuivre des prix est gardé.
- Outil : `affichettes/epiphanie-2027/build_victoire.py` + `victoire/victoire.json` — part des SVG Galzin et ne change que logo, palette et « chez Galzin » → « chez Victoire ».

## Contrôle du PDF d'impression de Noah (23/12/2026)

- Son PDF assemblé dans Illustrator (« IMPRESIN PREPA.pdf », 11 pages) confirme que **les A5 s'ouvrent chez lui comme sur nos aperçus** (calage Eroika 137 % correct, polices Impact et Eroika Slab Regular / Bold / Bold Italic incorporées).
- Gros fichiers : le connecteur Drive est limité à 10 Mo ; il met le fichier en « tous les utilisateurs disposant du lien » et on le télécharge par `curl` sur `drive.usercontent.google.com/download?id=…&export=download&confirm=t`, puis il remet « Limité ».
- Toujours vérifier dans un PDF d'impression : filets clairs sur les bords (images source), fonds perdus (ses plans de travail n'en ont pas), résolution réelle des photos, versions de texte à jour sur chaque page.
- **Image source trop petite pour un grand format** (A0 Minions : 1081 px, contours en dents de scie) : ne pas l'agrandir telle quelle. La réduire aux 2/3 pour lisser les contours, puis super-résolution ×4 (Real-ESRGAN x4plus, voir `affichettes/epiphanie-2027/build_a0.py` et `a0/source-agrandie-x4.jpg`). Noah a refusé le rendu « super pixelisé » de l'agrandissement simple.

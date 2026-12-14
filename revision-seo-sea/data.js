/* Contenu de révision — tiré du support « SEO & SEA », module SYSA727 (IDRAC PGE 4). */
window.D = {

/* ───────────── 7 séquences (fiches) ───────────── */
seq: [
{
  id: 1, slug: "moteurs-de-recherche", jour: "j1", type: "seo",
  title: "Comment fonctionne un moteur de recherche",
  desc: "Explorer, indexer, classer, afficher. Les 3 piliers du référencement naturel et 15 ans de mises à jour Google, de Panda à AI Overviews.",
  blocks: [
    { h: "Google domine, mais la page de résultats change", html: `
      <ul>
        <li>Google pèse environ <b>88,7 %</b> des recherches en France (mai 2026).</li>
        <li><b>22 juillet 2026</b> : AI Overviews et AI Mode arrivent dans la recherche Google en France, deux ans après leur lancement mondial.</li>
        <li>La SERP (page de résultats) mêle désormais réponses IA, annonces, résultats locaux, Shopping et vidéos.</li>
      </ul>
      <p class="note">On optimise pour Google d'abord, mais pour une page de résultats de plus en plus riche.</p>` },
    { h: "Les 4 étapes entre ta page et la page de résultats", html: `
      <ol class="flow">
        <li><b>Exploration</b><span>Le crawl. Googlebot suit les liens et le sitemap.xml ; le robots.txt lui indique où ne pas aller.</span></li>
        <li><b>Indexation</b><span>L'index. Google analyse et stocke la page : texte, images, balises, liens.</span></li>
        <li><b>Classement</b><span>Le ranking. Pour chaque requête, l'algorithme ordonne les pages : pertinence, qualité, expérience, popularité.</span></li>
        <li><b>Affichage</b><span>La SERP. Résultats organiques, annonces, local, Shopping, réponses IA.</span></li>
      </ol>
      <p class="note"><b>Tes outils :</b> robots.txt, sitemap.xml, Google Search Console (inspection d'URL, rapport d'indexation).</p>` },
    { h: "Les 3 piliers du référencement naturel", html: `
      <div class="cols">
        <div class="cell"><h4>1. Technique</h4><em>« Le site est-il accessible et rapide ? »</em><ul><li>Exploration et indexation</li><li>Vitesse, mobile, HTTPS</li><li>Structure et URL propres</li></ul></div>
        <div class="cell"><h4>2. Contenu</h4><em>« Répond-il vraiment à la recherche ? »</em><ul><li>Intention et mots-clés</li><li>Balises et sémantique</li><li>Fraîcheur, E-E-A-T</li></ul></div>
        <div class="cell"><h4>3. Popularité</h4><em>« Est-il recommandé par d'autres ? »</em><ul><li>Backlinks de qualité</li><li>Mentions de marque</li><li>Avis et notoriété</li></ul></div>
      </div>
      <p class="note">L'expérience utilisateur sert de fil conducteur aux trois.</p>` },
    { h: "15 ans d'algorithmes, une seule direction", html: `
      <div class="scroll"><table class="tbl">
        <tr><th>Année</th><th>Mise à jour</th><th>Ce qu'elle fait</th></tr>
        <tr><td class="num">2011</td><td>Panda</td><td>Pénalise les contenus pauvres ou dupliqués</td></tr>
        <tr><td class="num">2012</td><td>Penguin</td><td>Cible les liens artificiels</td></tr>
        <tr><td class="num">2015</td><td>RankBrain</td><td>Le machine learning interprète les requêtes</td></tr>
        <tr><td class="num">2019</td><td>BERT</td><td>Comprend le langage naturel</td></tr>
        <tr><td class="num">2021</td><td>Page Experience</td><td>Core Web Vitals pris en compte</td></tr>
        <tr><td class="num">2022</td><td>Helpful Content</td><td>Valorise le contenu écrit pour les humains</td></tr>
        <tr><td class="num">2026</td><td>AI Overviews FR</td><td>Réponses IA dans la SERP française</td></tr>
      </table></div>` }
  ],
  keep: [
    "Une page non explorée n'est pas indexée ; une page non indexée n'existe pas pour Google.",
    "Le SEO est un actif durable mais lent : on parle en mois, pas en jours. C'est là que le SEA entre en jeu.",
    "Chaque mise à jour récompense ce qui sert l'utilisateur et pénalise les raccourcis."
  ],
  memo: "Les 4 étapes : « E-I-C-A », Explorer, Indexer, Classer, Afficher. Pan<b>da</b> = contenu <b>d</b>upliqué. Pen<b>guin</b> : pense à une chaîne de pingouins, donc les <b>liens</b>. Ordre : Panda, Penguin, RankBrain, BERT, Page Experience, Helpful Content (11, 12, 15, 19, 21, 22)."
},
{
  id: 2, slug: "mots-cles-intention", jour: "j1", type: "seo",
  title: "Mots-clés et intention de recherche",
  desc: "Derrière chaque requête, un besoin et un type de page attendu. Les 4 intentions, les 4 critères de choix, la longue traîne et les opérateurs Google.",
  blocks: [
    { h: "Les 4 intentions de recherche", html: `
      <div class="scroll"><table class="tbl">
        <tr><th>Intention</th><th>Exemple</th><th>Page attendue</th></tr>
        <tr><td>Informationnelle</td><td>« comment isoler ses combles »</td><td>Un guide, un tutoriel, une FAQ</td></tr>
        <tr><td>Navigationnelle</td><td>« idrac montpellier »</td><td>La page officielle d'une marque ou d'un site</td></tr>
        <tr><td>Commerciale</td><td>« meilleure pompe à chaleur avis »</td><td>Un comparatif, des avis, un test</td></tr>
        <tr><td>Transactionnelle</td><td>« devis isolation combles montpellier »</td><td>Une page service, un prix, un formulaire</td></tr>
      </table></div>` },
    { h: "Choisir ses mots-clés : 4 critères", html: `
      <div class="cols">
        <div class="cell"><h4>Volume</h4><p>Combien de recherches par mois ?</p></div>
        <div class="cell"><h4>Difficulté</h4><p>Qui occupe déjà le top 10 ?</p></div>
        <div class="cell"><h4>Intention</h4><p>Quelle page Google attend-il ?</p></div>
        <div class="cell"><h4>Valeur business</h4><p>Ce trafic peut-il convertir ?</p></div>
      </div>
      <p class="note"><b>Outils :</b> Google Keyword Planner, Search Console, Semrush / Ahrefs, suggestions Google et « Autres questions posées ».</p>` },
    { h: "La longue traîne", html: `
      <div class="cols">
        <div class="cell"><h4>« isolation »</h4><p>Gros volume, concurrence forte, intention floue.</p></div>
        <div class="cell"><h4>« isolation combles perdus prix montpellier »</h4><p>Peu de volume, mais intention claire, concurrence faible et visiteurs mieux qualifiés.</p></div>
      </div>` },
    { h: "Google comme outil d'audit : les opérateurs", html: `
      <div class="scroll"><table class="tbl">
        <tr><th>Opérateur</th><th>Ce qu'il fait</th></tr>
        <tr><td><code>site:monsite.fr</code></td><td>Pages indexées d'un site (estimation)</td></tr>
        <tr><td><code>"isolation combles"</code></td><td>Expression exacte</td></tr>
        <tr><td><code>isolation -emploi</code></td><td>Exclut un terme</td></tr>
        <tr><td><code>intitle:devis</code></td><td>Mot présent dans le titre de la page</td></tr>
        <tr><td><code>filetype:pdf</code></td><td>Type de fichier</td></tr>
        <tr><td><code>isolation OR rénovation</code></td><td>L'un ou l'autre</td></tr>
      </table></div>
      <p class="note">Questions à se poser sur son entreprise : combien de pages sont indexées ? Qui est dans le top 3 sur le mot-clé principal ? Quelles questions remontent dans « Autres questions posées » ? Les concurrents ont-ils des annonces sur ce mot-clé ?</p>` }
  ],
  keep: [
    "Un mot-clé = une intention = un type de page. Se tromper d'intention, c'est ne jamais se positionner.",
    "La longue traîne apporte moins de volume mais des visiteurs plus qualifiés : c'est souvent là qu'une PME gagne."
  ],
  memo: "Les 4 intentions suivent le parcours d'achat : je m'<b>I</b>nforme, je <b>N</b>avigue, je <b>C</b>ompare, je <b>T</b>ransacte. Les 4 critères : « V-D-I-V », Volume, Difficulté, Intention, Valeur business."
},
{
  id: 3, slug: "page-optimisee", jour: "j1", type: "seo",
  title: "La page optimisée",
  desc: "Balises, structure, maillage : ce que Google lit en premier. Title, meta description, H1, URL, images, données structurées et champ sémantique.",
  blocks: [
    { h: "Anatomie d'une page optimisée", html: `
      <div class="serp-demo"><div class="u">renov-occitanie.fr › isolation-combles</div><div class="t">Isolation des combles à Montpellier | Devis gratuit en 48 h</div><div class="d">Isolation des combles perdus par soufflage. Artisan RGE, aides déduites du devis. Étude gratuite sous 48 h.</div></div>
      <div class="scroll"><table class="tbl">
        <tr><th>Élément</th><th>La règle</th></tr>
        <tr><td>Balise title</td><td>Unique, mot-clé en tête, environ 55 à 60 caractères (Google tronque en pixels). C'est le titre cliquable.</td></tr>
        <tr><td>Meta description</td><td>Environ 150 à 160 caractères. Pas un critère de classement, mais elle joue sur le CTR : c'est l'argument de clic.</td></tr>
        <tr><td>H1 + Hn</td><td>Un seul H1, puis une hiérarchie H2 / H3 logique.</td></tr>
        <tr><td>URL</td><td>Courte, en minuscules, mots séparés par des tirets.</td></tr>
        <tr><td>Images</td><td>Attribut alt descriptif, fichiers légers.</td></tr>
        <tr><td>Données structurées</td><td>schema.org pour les résultats enrichis (avis, FAQ, produits).</td></tr>
      </table></div>` },
    { h: "Maillage interne", html: `
      <ul>
        <li>Toute page stratégique à <b>3 clics maximum</b> de l'accueil (règle pratique).</li>
        <li>Ancres descriptives, jamais « cliquez ici ».</li>
        <li>Aucune page orpheline (une page vers laquelle aucun lien interne ne pointe).</li>
      </ul>
      <p class="note">Structure type : Accueil → catégories (Isolation, Chauffage, Aides) → pages détaillées (Combles, Murs, PAC, Poêle, Prime, CEE).</p>` },
    { h: "Champ sémantique", html: `
      <p>Pour la requête « isolation des combles », une bonne page parle aussi de : laine de verre, soufflage, combles perdus, résistance thermique, pare-vapeur, artisan RGE, aides à la rénovation, devis.</p>
      <p class="note">Les termes associés prouvent à Google que la page traite le sujet en profondeur, pas seulement le mot-clé.</p>` },
    { h: "Exercice du cours : les erreurs à repérer", html: `
      <p>Dans le code vu en cours (<code>&lt;title&gt;Accueil&lt;/title&gt;</code>…), il fallait trouver au moins 6 problèmes : title générique, pas de meta description, H1 sans mot-clé, balise H2 mal fermée, image sans attribut alt, ancre « cliquez ici » sur un lien vide, deuxième H1.</p>
      <p class="note">Tu peux le refaire dans l'onglet <a href="#entrainement">Entraînements</a>.</p>` }
  ],
  keep: [
    "Le maillage guide le robot et distribue l'autorité ; la sémantique prouve que tu maîtrises le sujet.",
    "Une page optimisée combine balises propres, contenu utile, maillage et vitesse."
  ],
  memo: "Les 6 éléments : « T-M-H-U-I-D », Title, Meta, Hn, URL, Images, Données structurées. Les chiffres : title 55-60, meta 150-160, 1 seul H1, 3 clics."
},
{
  id: 4, slug: "technique-contenu", jour: "j1", type: "seo",
  title: "Optimisation technique et contenu",
  desc: "Core Web Vitals, check-list d'indexation, boîte à outils de l'audit SEO et contenu « people-first » selon la grille E-E-A-T de Google.",
  blocks: [
    { h: "Core Web Vitals : les 3 seuils à connaître", html: `
      <div class="cols">
        <div class="cell"><h4>LCP ≤ 2,5 s</h4><em>Largest Contentful Paint</em><p>Chargement : le plus grand élément visible s'affiche vite.</p></div>
        <div class="cell"><h4>INP ≤ 200 ms</h4><em>Interaction to Next Paint</em><p>Réactivité : la page répond vite aux clics. Remplace le FID depuis mars 2024.</p></div>
        <div class="cell"><h4>CLS ≤ 0,1</h4><em>Cumulative Layout Shift</em><p>Stabilité : rien ne bouge pendant le chargement.</p></div>
      </div>
      <p class="note">Seuils « bons », mesurés au 75<sup>e</sup> percentile des visites réelles.</p>` },
    { h: "La check-list technique d'indexation", html: `
      <div class="scroll"><table class="tbl">
        <tr><th>Réglage</th><th>À quoi il sert</th></tr>
        <tr><td>robots.txt</td><td>Indique aux robots ce qu'ils peuvent explorer. Bloquer l'exploration ≠ désindexer.</td></tr>
        <tr><td>Balise noindex</td><td>Retire une page de l'index : remerciement, filtres, doublons.</td></tr>
        <tr><td>sitemap.xml</td><td>Liste les URL à faire découvrir ; à déclarer dans la Search Console.</td></tr>
        <tr><td>Canonical</td><td>Désigne la version de référence quand plusieurs URL affichent le même contenu.</td></tr>
        <tr><td>Redirections</td><td>301 = déplacement définitif (signaux transférés) ; 302 = temporaire.</td></tr>
        <tr><td>Mobile et HTTPS</td><td>Google indexe la version mobile en priorité ; HTTPS est le standard.</td></tr>
      </table></div>` },
    { h: "La boîte à outils de l'audit SEO", html: `
      <div class="scroll"><table class="tbl">
        <tr><th>Outil</th><th>Prix</th><th>Ce qu'il montre</th></tr>
        <tr><td>Google Search Console</td><td>Gratuit</td><td>Requêtes, impressions, clics et positions ; pages indexées et erreurs ; Core Web Vitals réels.</td></tr>
        <tr><td>Screaming Frog</td><td>Gratuit jusqu'à 500 URL</td><td>Crawl du site : liens cassés, redirections, titles et meta manquants, contenus dupliqués.</td></tr>
        <tr><td>PageSpeed Insights</td><td>Gratuit</td><td>Core Web Vitals (données réelles + laboratoire) et recommandations de performance.</td></tr>
        <tr><td>Semrush</td><td>Payant</td><td>Mots-clés, positions, concurrents, backlinks et audit de site.</td></tr>
      </table></div>` },
    { h: "Un contenu SEO-friendly : E-E-A-T et « people-first »", html: `
      <div class="cols">
        <div class="cell"><h4>Expérience</h4><p>Un vécu réel du sujet : tests, terrain.</p></div>
        <div class="cell"><h4>Expertise</h4><p>La compétence de l'auteur.</p></div>
        <div class="cell"><h4>Autorité</h4><p>La reconnaissance par d'autres sources.</p></div>
        <div class="cell"><h4>Fiabilité (Trust)</h4><p>Exactitude, transparence, sécurité : le pilier central.</p></div>
      </div>
      <p class="note"><b>Le test « people-first » :</b> le contenu apporte-t-il une information originale ? Le visiteur repart-il satisfait, sans chercher ailleurs ? Est-il écrit pour un public, pas pour le moteur ? Formats efficaces : guides, FAQ, comparatifs, études de cas, vidéos.</p>` },
    { h: "Débat : contenu généré par IA", html: `
      <p>Google évalue la qualité du contenu, pas l'outil qui l'a produit. En revanche, il sanctionne la production de masse sans valeur ajoutée.</p>
      <ul>
        <li><b>Accélérateur :</b> bien briefée et relue, l'IA produit plus vite des contenus structurés et complets.</li>
        <li><b>Bombe à retardement :</b> des milliers de pages interchangeables, sans expérience réelle, exposent à une sanction et à une perte de confiance.</li>
      </ul>` }
  ],
  keep: [
    "La vitesse ne fait pas ranker un mauvais contenu, mais une page lente perd ses visiteurs, en SEO comme en SEA.",
    "robots.txt bloque l'exploration, pas l'indexation : pour sortir une page de Google, c'est noindex.",
    "Trois outils gratuits suffisent pour un premier audit sérieux : Search Console, Screaming Frog, PageSpeed.",
    "E-E-A-T n'est pas un réglage technique : c'est la grille des évaluateurs qualité de Google."
  ],
  memo: "Les seuils se suivent : <b>2,5</b> secondes, <b>200</b> millisecondes, <b>0,1</b>. LCP = <b>L</b>oading (chargement), INP = <b>I</b>nteraction (réactivité), CLS = <b>S</b>tabilité. 30<b>1</b> = <b>1</b> fois pour toutes (définitif), 30<b>2</b> = temporaire."
},
{
  id: 5, slug: "google-ads-encheres", jour: "j2", type: "sea",
  title: "Google Ads : la logique de l'enchère",
  desc: "Acheter une requête, au bon prix, avec la bonne annonce. Structure du compte, correspondances, Quality Score, Ad Rank et stratégies d'enchères.",
  blocks: [
    { h: "SEO et SEA : concurrents ou coéquipiers ?", html: `
      <div class="cols">
        <div class="cell"><h4>SEO, référencement naturel</h4><ul><li>Pas de coût au clic, mais un investissement en contenu et en technique</li><li>Résultats en mois, actif durable</li><li>Crédibilité des résultats organiques</li></ul></div>
        <div class="cell"><h4>SEA, référencement payant</h4><ul><li>Visibilité immédiate, pilotable au jour le jour</li><li>Coût à chaque clic : le trafic s'arrête avec le budget</li><li>Terrain de test rapide des mots-clés et des messages</li></ul></div>
      </div>
      <ol class="flow" style="margin-top:10px">
        <li><b>Landing optimisée</b><span>SEO, vitesse, pertinence</span></li>
        <li><b>Quality Score en hausse</b><span>Google juge l'annonce plus utile</span></li>
        <li><b>CPC en baisse</b><span>Tu paies moins cher le même clic</span></li>
      </ol>` },
    { h: "La structure d'un compte Google Ads", html: `
      <div class="scroll"><table class="tbl">
        <tr><th>Niveau</th><th>Ce qu'on y règle</th></tr>
        <tr><td>Compte</td><td>Identité, facturation, accès utilisateurs</td></tr>
        <tr><td>Campagne</td><td>Réseau, objectif, budget quotidien, enchères, zones, langues</td></tr>
        <tr><td>Groupe d'annonces</td><td>Un thème serré de mots-clés</td></tr>
        <tr><td>Annonces et mots-clés</td><td>L'annonce répond exactement aux mots-clés du groupe</td></tr>
      </table></div>
      <p class="note"><b>Exemple :</b> campagne « Search, Isolation, Hérault ». Groupe « isolation combles » : isolation combles prix, isolation combles perdus, devis isolation combles. Groupe « isolation murs » : isolation murs intérieur, isolation par l'extérieur prix.</p>` },
    { h: "Mots-clés, correspondances et annonces", html: `
      <div class="scroll"><table class="tbl">
        <tr><th>Correspondance</th><th>Syntaxe</th><th>Effet</th></tr>
        <tr><td>Exacte</td><td><code>[isolation combles]</code></td><td>La requête a le même sens que le mot-clé : contrôle maximal, volume réduit.</td></tr>
        <tr><td>Expression</td><td><code>"isolation combles"</code></td><td>La requête inclut le sens du mot-clé : le bon équilibre pour démarrer.</td></tr>
        <tr><td>Large</td><td><code>isolation combles</code></td><td>Google élargit aux requêtes liées : du volume, à encadrer par des négatifs.</td></tr>
      </table></div>
      <ul style="margin-top:12px">
        <li><b>Mots-clés négatifs :</b> -gratuit, -emploi, -formation. Le réflexe qui protège le budget dès le jour 1.</li>
        <li><b>Annonces responsives (RSA) :</b> jusqu'à 15 titres (30 caractères) et 4 descriptions (90 caractères), combinés par Google.</li>
        <li><b>Composants :</b> liens annexes, accroches, appel, lieu. Plus de surface, meilleur CTR.</li>
      </ul>` },
    { h: "Quality Score et Ad Rank", html: `
      <div class="cols">
        <div class="cell"><h4>Niveau de qualité (1 à 10)</h4><ol><li><b>Taux de clic attendu :</b> l'annonce donne-t-elle envie de cliquer ?</li><li><b>Pertinence de l'annonce :</b> répond-elle exactement à la requête ?</li><li><b>Expérience sur la page :</b> la landing est-elle utile, rapide, mobile ?</li></ol></div>
        <div class="cell"><h4>L'Ad Rank décide de la position</h4><p>Il combine l'enchère, la qualité de l'annonce, les seuils, le contexte de la recherche et l'impact des composants.</p><ul style="margin-top:8px"><li>Une annonce plus pertinente peut passer devant une enchère plus élevée.</li><li>Améliorer la qualité fait baisser le CPC réellement payé.</li><li>Le budget ne rattrape jamais durablement une annonce médiocre.</li></ul></div>
      </div>` },
    { h: "Choisir sa stratégie d'enchères", html: `
      <div class="scroll"><table class="tbl">
        <tr><th>Objectif</th><th>Stratégie</th><th>Quand l'utiliser</th></tr>
        <tr><td>Trafic</td><td>Maximiser les clics</td><td>Lancement, notoriété, collecte des premières données</td></tr>
        <tr><td>Contrôle</td><td>CPC manuel</td><td>Petits budgets, apprentissage, mots-clés sensibles</td></tr>
        <tr><td>Leads / ventes</td><td>Maximiser les conversions</td><td>Une fois le suivi des conversions en place</td></tr>
        <tr><td>Coût maîtrisé</td><td>CPA cible</td><td>Conversions régulières, coût par lead connu</td></tr>
        <tr><td>E-commerce</td><td>ROAS cible</td><td>Ventes avec valeur de conversion remontée</td></tr>
      </table></div>
      <p class="note">L'objectif décide de la stratégie, jamais l'inverse.</p>` },
    { h: "Débat : faut-il suivre les recommandations de Google ?", html: `
      <p>L'interface pousse en permanence des recommandations et un « score d'optimisation » : requête large, enchères automatiques, budget en hausse.</p>
      <ul>
        <li><b>Suivre le guide :</b> Google dispose de plus de données que n'importe quel annonceur.</li>
        <li><b>Garder l'esprit critique :</b> beaucoup de recommandations élargissent la dépense. Le score mesure l'alignement avec les pratiques Google, pas ta rentabilité. On applique, mais on audite.</li>
      </ul>` }
  ],
  keep: [
    "Le SEA apporte visibilité et données immédiates ; le SEO capitalise sur ce qui convertit.",
    "Une structure lisible = des enchères pilotables et un Quality Score qui monte. Le désordre se paie en euros.",
    "Structure lisible + annonces pertinentes = Quality Score élevé = CPC plus bas.",
    "Pas d'enchères intelligentes sans conversions trackées : l'algorithme apprend de ce que tu mesures."
  ],
  memo: "La hiérarchie « C-C-G-A » : Compte, Campagne, Groupe, Annonces. Les correspondances se lisent sur la ponctuation : <b>[crochets]</b> = cadenas (exacte), <b>\"guillemets\"</b> = expression, <b>rien</b> = large. Les chiffres RSA : 15 × 30, 4 × 90."
},
{
  id: 6, slug: "mesurer-piloter-iterer", jour: "j2", type: "sea",
  title: "Mesurer, piloter, itérer",
  desc: "Les KPIs et leurs formules, le budget à rebours et le ROI, le tracking, le tableau de bord en 3 étages et la méthode test & learn.",
  blocks: [
    { h: "Les KPIs à suivre", html: `
      <div class="scroll"><table class="tbl">
        <tr><th>KPI SEA</th><th>Formule</th><th>Ce qu'il diagnostique</th></tr>
        <tr><td>Impressions</td><td>Nombre d'affichages</td><td>La visibilité</td></tr>
        <tr><td>CTR</td><td>Clics ÷ impressions</td><td>L'attractivité de l'annonce</td></tr>
        <tr><td>CPC</td><td>Coût ÷ clics</td><td>Le prix du trafic</td></tr>
        <tr><td>Taux de conversion</td><td>Conversions ÷ clics</td><td>La landing et l'offre</td></tr>
        <tr><td>CPA</td><td>Coût ÷ conversions</td><td>Le prix d'un client</td></tr>
        <tr><td>ROAS</td><td>CA ÷ dépense</td><td>Le retour par euro investi</td></tr>
      </table></div>
      <p class="note"><b>Côté SEO</b> (Search Console + GA4) : positions moyennes, impressions et clics organiques, CTR organique, pages indexées, trafic organique et conversions.</p>` },
    { h: "Construire son budget à rebours, puis le ROI", html: `
      <ol class="flow">
        <li><b>Partir de l'objectif</b><span>40 ventes par mois, panier moyen 80 €</span></li>
        <li><b>Remonter la chaîne</b><span>40 ventes ÷ 2 % de conversion = 2 000 clics</span></li>
        <li><b>Chiffrer</b><span>2 000 clics × 0,60 € (Keyword Planner) ≈ 1 200 € / mois</span></li>
        <li><b>Répartir</b><span>Par campagne, avec 10 à 15 % réservés aux tests</span></li>
      </ol>
      <div class="scroll" style="margin-top:10px"><table class="tbl">
        <tr><th>Calcul du ROI</th><th>Résultat</th></tr>
        <tr><td>Chiffre d'affaires</td><td class="num">40 × 80 € = 3 200 €</td></tr>
        <tr><td>ROAS</td><td class="num">3 200 ÷ 1 200 ≈ 2,7</td></tr>
        <tr><td>Profit (marge brute 50 %)</td><td class="num">1 600 € − 1 200 € = 400 €</td></tr>
        <tr><td>ROI</td><td class="num">400 ÷ 1 200 ≈ +33 %</td></tr>
        <tr><td>Même calcul à 1 % de conversion</td><td class="num">ROI ≈ −33 %</td></tr>
      </table></div>` },
    { h: "Le tracking, condition de tout pilotage", html: `
      <div class="cols">
        <div class="cell"><h4>1. Balise de conversion</h4><p>Via Google Tag Manager : ventes, leads, appels. La donnée qui nourrit les enchères.</p></div>
        <div class="cell"><h4>2. GA4 lié à Google Ads</h4><p>Comportement après le clic, import des conversions, audiences.</p></div>
        <div class="cell"><h4>3. Auto-tagging et UTM</h4><p>GCLID automatique côté Google Ads ; UTM sur tous les autres liens.</p></div>
        <div class="cell"><h4>4. Contrôle qualité</h4><p>Tag Assistant et mode aperçu : chaque conversion se déclenche une fois, au bon moment.</p></div>
      </div>` },
    { h: "Un tableau de bord SEO et SEA en 3 étages", html: `
      <div class="scroll"><table class="tbl">
        <tr><th>Étage</th><th>Contenu</th><th>La question</th></tr>
        <tr><td>1. Business</td><td>Conversions, CA, CPA, ROAS</td><td>La vue direction : est-ce rentable ?</td></tr>
        <tr><td>2. Acquisition</td><td>Trafic organique vs payant, positions, CTR</td><td>La vue marketing : d'où vient la performance ?</td></tr>
        <tr><td>3. Diagnostic</td><td>Quality Score, termes de recherche, pages lentes</td><td>La vue opérationnelle : quoi corriger ?</td></tr>
      </table></div>
      <p class="note"><b>Sources :</b> GA4, Search Console, Google Ads, Semrush. <b>Assemblage :</b> Looker Studio, gratuit, avec connecteurs Google natifs.</p>` },
    { h: "Test & learn : la méthode d'itération", html: `
      <ol class="flow">
        <li><b>Hypothèse</b><span>Je suppose : « un titre avec le prix augmentera le CTR ».</span></li>
        <li><b>Test</b><span>Je compare : une seule variable, deux versions en parallèle.</span></li>
        <li><b>Lecture</b><span>J'attends : assez de données avant de conclure, pas de verdict à J+2.</span></li>
        <li><b>Décision</b><span>Je tranche : on garde le gagnant, on relance un nouveau test.</span></li>
      </ol>
      <p class="note"><b>Terrains de test :</b> titres d'annonces (RSA), pages de destination, stratégies d'enchères (expériences Google Ads), balises title en SEO.</p>` }
  ],
  keep: [
    "Lis la chaîne : CTR faible = annonce ; conversion faible = landing ; CPA élevé = les deux.",
    "Un budget se justifie par le calcul, jamais par « ce qu'on met d'habitude ».",
    "Sans conversion mesurée : pas de pilotage, pas d'enchères intelligentes, pas de ROI démontrable.",
    "Un tableau de bord répond à une question par étage, pas un mur de chiffres.",
    "Optimiser = des petites décisions régulières fondées sur les données, pas une refonte paniquée."
  ],
  memo: "Tous les « coûts par » se calculent pareil : <b>coût ÷ la chose</b> (CPC = coût ÷ clics, CPA = coût ÷ conversions). Tous les « taux » : <b>le petit ÷ le grand</b> (CTR = clics ÷ impressions). Budget à rebours : Ventes → Clics → Euros."
},
{
  id: 7, slug: "strategies-avancees-veille", jour: "j3", type: "seo",
  title: "Stratégies avancées et veille",
  desc: "SEO local et international, Display, YouTube, Shopping et Performance Max, recherche générative (GEO), white hat contre black hat, routine de veille.",
  blocks: [
    { h: "SEO local et SEO international", html: `
      <div class="cols">
        <div class="cell"><h4>SEO local, « près de chez moi »</h4><ul><li>Fiche Google Business Profile complète : catégories, horaires, photos, posts</li><li>Avis clients : en obtenir régulièrement et y répondre</li><li>Nom, adresse, téléphone identiques partout</li><li>Pages locales sur le site : ville, zone d'intervention</li></ul></div>
        <div class="cell"><h4>SEO international, par marché</h4><ul><li>Balises hreflang : la bonne langue et le bon pays pour chaque version</li><li>Structure : domaine pays (.de), sous-dossier (/de/) ou sous-domaine (de.)</li><li>Localiser ≠ traduire : les mots-clés changent d'un pays à l'autre</li><li>Google n'est pas leader partout : Baidu en Chine, Naver en Corée du Sud</li></ul></div>
      </div>` },
    { h: "Au-delà du Search : les autres réseaux Google", html: `
      <div class="scroll"><table class="tbl">
        <tr><th>Réseau</th><th>Format</th><th>Rôle</th></tr>
        <tr><td>Display</td><td>Bannières sur des millions de sites et d'applications</td><td>Notoriété à CPM bas, remarketing</td></tr>
        <tr><td>YouTube</td><td>In-stream désactivable, bumper de 6 s, in-feed</td><td>Notoriété et considération</td></tr>
        <tr><td>Shopping</td><td>Fiches produit (image, prix, marchand) issues du flux Merchant Center</td><td>Intention d'achat forte</td></tr>
        <tr><td>Performance Max</td><td>Une campagne, tous les inventaires Google</td><td>Pilotée par l'IA à partir de tes objectifs de conversion</td></tr>
      </table></div>` },
    { h: "La recherche générative arrive en France", html: `
      <p>Depuis le <b>22 juillet 2026</b>, AI Overviews et AI Mode sont déployés dans la recherche Google en France.</p>
      <div class="scroll" style="margin-top:10px"><table class="tbl">
        <tr><th>Pour qui</th><th>Ce qui change</th></tr>
        <tr><td>Le SEO</td><td>Risque de moins de clics sur certaines requêtes informationnelles : l'enjeu devient d'être cité comme source.</td></tr>
        <tr><td>Le SEA</td><td>Google teste des emplacements publicitaires dans ces expériences IA.</td></tr>
        <tr><td>Les éditeurs</td><td>Possibilité de refuser l'affichage dans les fonctionnalités génératives via la Search Console.</td></tr>
        <tr><td>Être cité (GEO)</td><td>Contenus structurés, faits sourcés, E-E-A-T, données structurées.</td></tr>
      </table></div>` },
    { h: "White hat contre black hat", html: `
      <div class="cols">
        <div class="cell"><h4>Black hat, interdit par Google</h4><ul><li>Cloaking : un contenu pour Google, un autre pour l'humain</li><li>Bourrage de mots-clés</li><li>Liens artificiels achetés ou échangés</li><li>Contenu produit à grande échelle sans valeur</li><li>Abus de réputation d'un site tiers</li></ul><p style="margin-top:8px"><b>Risques :</b> action manuelle, désindexation, chute du trafic.</p></div>
        <div class="cell"><h4>White hat, durable</h4><ul><li>Contenus utiles et originaux</li><li>Liens éditoriaux gagnés : RP digitales, partenariats</li><li>Technique propre et UX soignée</li><li>Données structurées honnêtes</li></ul><p style="margin-top:8px"><b>Plus lent, mais les acquis restent.</b></p></div>
      </div>` },
    { h: "Outils et routine de veille", html: `
      <div class="scroll"><table class="tbl">
        <tr><th>Outil</th><th>Pour suivre</th></tr>
        <tr><td>Search Central Blog</td><td>Les annonces officielles et l'état des mises à jour Google</td></tr>
        <tr><td>Google Trends</td><td>La saisonnalité et les sujets émergents</td></tr>
        <tr><td>Centre de transparence</td><td>Les annonces actives de tes concurrents sur Google</td></tr>
        <tr><td>Semrush / Ahrefs</td><td>Positions, mots-clés et backlinks des concurrents</td></tr>
        <tr><td>Abondance, WebRankInfo</td><td>L'actualité du SEO et du SEA, en français</td></tr>
      </table></div>
      <p class="note"><b>Routine :</b> 30 minutes par semaine. Une alerte, un tableau, une décision.</p>` },
    { h: "La question centrale du module", html: `
      <p><b>À l'heure des réponses générées par l'IA, faut-il encore investir dans le SEO… ou tout miser sur le SEA ?</b></p>
      <p class="note">Ce que le module apporte : SEO et SEA se nourrissent (données de requêtes, Quality Score, pages de destination). L'IA change la forme de la SERP, pas le besoin d'être la meilleure réponse.</p>` }
  ],
  keep: [
    "Local comme international : on part des requêtes de la cible, pas d'une traduction de son site.",
    "Le Search capte la demande ; Display et YouTube la créent ; Shopping la convertit.",
    "On n'optimise plus seulement pour un clic, mais pour être la source que l'IA cite.",
    "Une pénalité peut effacer des années de travail : le raccourci coûte souvent plus cher que le chemin.",
    "La veille n'a de valeur que si elle débouche sur une action : un test, une correction, une opportunité."
  ],
  memo: "Local = « G-A-N-P » : Google Business Profile, Avis, NAP identique, Pages locales. International = hreflang + structure + localisation. Réseaux : Search <b>capte</b>, Display et YouTube <b>créent</b>, Shopping <b>convertit</b>."
}
],

/* 5 idées à emporter (dernière diapo du module) */
ideas: [
  "Google explore, indexe et classe : la technique ouvre la porte, le contenu fait la différence.",
  "Tout part de l'intention de recherche : un mot-clé, une intention, une page.",
  "Le SEA achète l'immédiateté et des données ; le SEO construit un actif durable.",
  "Un budget se calcule, une campagne se pilote, un résultat se mesure.",
  "La recherche évolue (IA, local, nouveaux formats) : la veille et l'éthique protègent la stratégie."
],

/* ───────────── QCM : [question, bonne réponse, faux, faux, faux, explication] ───────────── */
qcm: {
1: [
  ["Dans quel ordre Google traite-t-il une page avant de l'afficher ?", "Exploration, indexation, classement, affichage", "Indexation, exploration, classement, affichage", "Classement, exploration, indexation, affichage", "Exploration, classement, indexation, affichage", "Crawl, index, ranking, SERP. Sans exploration pas d'indexation ; sans indexation pas de classement."],
  ["Quel fichier indique à Googlebot les zones du site à ne pas explorer ?", "robots.txt", "sitemap.xml", "schema.org", "hreflang", "Le robots.txt dit où ne pas aller. Le sitemap.xml fait l'inverse : il liste les URL à découvrir."],
  ["Que retient le cours à propos d'une page non indexée ?", "Elle n'existe pas pour Google", "Elle est classée, mais en page 2", "Elle n'apparaît que sur mobile", "Elle n'apparaît que dans les annonces", "Une page non explorée n'est pas indexée ; une page non indexée n'existe pas pour Google."],
  ["Quels sont les 3 piliers du référencement naturel ?", "Technique, contenu, popularité", "Technique, budget, enchères", "Contenu, publicité, réseaux sociaux", "Vitesse, mots-clés, annonces", "Technique, contenu, popularité, avec l'expérience utilisateur en fil conducteur."],
  ["À quelle question répond le pilier « popularité » ?", "Le site est-il recommandé par d'autres ?", "Le site est-il accessible et rapide ?", "Le contenu répond-il vraiment à la recherche ?", "Le site est-il rentable ?", "Popularité = backlinks de qualité, mentions de marque, avis et notoriété."],
  ["Quel pilier couvre « vitesse, mobile, HTTPS » ?", "La technique", "Le contenu", "La popularité", "Aucun des trois", "Technique : exploration et indexation, vitesse, mobile, HTTPS, structure et URL propres."],
  ["Que pénalise la mise à jour Panda (2011) ?", "Les contenus pauvres ou dupliqués", "Les liens artificiels", "Les pages lentes sur mobile", "Les sites sans HTTPS", "Panda = qualité du contenu. Les liens, c'est Penguin."],
  ["Que cible la mise à jour Penguin (2012) ?", "Les liens artificiels", "Les contenus dupliqués", "Les requêtes en langage naturel", "Les Core Web Vitals", "Penguin vise les liens achetés ou échangés pour manipuler le classement."],
  ["Quelle mise à jour a fait entrer les Core Web Vitals dans le classement ?", "Page Experience (2021)", "Helpful Content (2022)", "BERT (2019)", "RankBrain (2015)", "Page Experience, en 2021."],
  ["Qu'apporte RankBrain (2015) ?", "Le machine learning interprète les requêtes", "La pénalisation des liens achetés", "L'indexation de la version mobile en priorité", "Les réponses IA dans la SERP", "RankBrain utilise le machine learning pour interpréter les requêtes."],
  ["Que fait BERT (2019) ?", "Il comprend le langage naturel", "Il mesure la vitesse des pages", "Il sanctionne le contenu dupliqué", "Il classe les annonces", "BERT aide Google à comprendre le langage naturel des requêtes."],
  ["Que valorise Helpful Content (2022) ?", "Le contenu écrit pour les humains", "Le contenu le plus long", "Le contenu le plus récent", "Le contenu avec le plus de mots-clés", "Helpful Content valorise le contenu utile, écrit pour un public et non pour le moteur."],
  ["Quand AI Overviews et AI Mode arrivent-ils dans la recherche Google en France ?", "Le 22 juillet 2026", "En mars 2024", "Le 12 octobre 2025", "En janvier 2022", "22 juillet 2026, deux ans après leur lancement mondial."],
  ["Quelle est la part de marché de Google en France (mai 2026) ?", "Environ 89 %", "Environ 55 %", "Environ 70 %", "Environ 99 %", "88,69 % selon StatCounter. Google domine, mais la page de résultats change."],
  ["Quel est le bon ordre chronologique ?", "Panda, Penguin, RankBrain, BERT, Page Experience, Helpful Content", "Penguin, Panda, BERT, RankBrain, Helpful Content, Page Experience", "Panda, RankBrain, Penguin, Page Experience, BERT, Helpful Content", "BERT, Panda, Penguin, RankBrain, Helpful Content, Page Experience", "2011, 2012, 2015, 2019, 2021, 2022."],
  ["Quels critères l'algorithme combine-t-il pour classer les pages ?", "Pertinence, qualité, expérience, popularité", "Enchère, budget, Quality Score, composants", "Ancienneté du domaine et nombre de pages", "Volume, difficulté, intention, valeur", "Pour chaque requête : pertinence, qualité, expérience, popularité."],
  ["Où vérifier si une URL précise est indexée ?", "Dans Google Search Console (inspection d'URL)", "Dans Google Trends", "Dans Looker Studio", "Dans Google Tag Manager", "La Search Console propose l'inspection d'URL et le rapport d'indexation."],
  ["Comment le cours qualifie-t-il le SEO ?", "Un actif durable mais lent : on parle en mois", "Un levier immédiat, pilotable au jour le jour", "Un coût payé à chaque clic", "Un terrain de test rapide des messages", "Durable mais lent. Les trois autres réponses décrivent le SEA."]
],
2: [
  ["« comment isoler ses combles » : quelle intention ?", "Informationnelle", "Navigationnelle", "Commerciale", "Transactionnelle", "L'internaute veut apprendre. Page attendue : un guide, un tutoriel, une FAQ."],
  ["« idrac montpellier » : quelle intention ?", "Navigationnelle", "Informationnelle", "Commerciale", "Transactionnelle", "L'internaute cherche la page officielle d'une marque ou d'un site."],
  ["« meilleure pompe à chaleur avis » : quelle intention ?", "Commerciale", "Informationnelle", "Navigationnelle", "Transactionnelle", "Il compare avant d'acheter. Page attendue : un comparatif, des avis, un test."],
  ["« devis isolation combles montpellier » : quelle intention ?", "Transactionnelle", "Informationnelle", "Navigationnelle", "Commerciale", "Il veut passer à l'action. Page attendue : une page service, un prix, un formulaire."],
  ["Quelle page Google attend-il pour une intention commerciale ?", "Un comparatif, des avis, un test", "Un guide ou un tutoriel", "La page officielle de la marque", "Un formulaire de devis", "Commerciale = phase de comparaison."],
  ["Quels sont les 4 critères pour choisir un mot-clé ?", "Volume, difficulté, intention, valeur business", "Volume, CPC, CTR, ROAS", "Longueur, langue, pays, appareil", "Title, meta, H1, URL", "Volume, difficulté, intention, valeur business."],
  ["Que mesure le critère « difficulté » ?", "Qui occupe déjà le top 10", "Le nombre de recherches par mois", "Le coût par clic du mot-clé", "La longueur du mot-clé", "Difficulté = la concurrence déjà installée sur la première page."],
  ["Qu'est-ce qui caractérise un mot-clé de longue traîne ?", "Peu de volume, intention claire, concurrence faible", "Gros volume, concurrence forte, intention floue", "Gros volume et concurrence faible", "Un mot unique et très générique", "Ex. « isolation combles perdus prix montpellier » : moins de volume mais des visiteurs mieux qualifiés."],
  ["Pourquoi la longue traîne intéresse-t-elle une PME ?", "Les visiteurs sont plus qualifiés et la concurrence plus faible", "Elle apporte le plus gros volume de trafic", "Elle ne demande aucun contenu", "Elle garantit la première position", "C'est souvent là qu'une PME gagne."],
  ["Que fait l'opérateur site:monsite.fr ?", "Il estime les pages indexées d'un site", "Il affiche la vitesse du site", "Il liste les backlinks du site", "Il bloque le site dans les résultats", "site: donne une estimation des pages indexées."],
  ["À quoi servent les guillemets dans une recherche Google ?", "À chercher l'expression exacte", "À exclure un terme", "À chercher dans le titre", "À chercher un type de fichier", "\"isolation combles\" = expression exacte."],
  ["Quel opérateur trouve un mot présent dans le titre d'une page ?", "intitle:", "site:", "filetype:", "OR", "intitle:devis = le mot « devis » est dans le titre de la page."],
  ["Que fait le signe moins dans « isolation -emploi » ?", "Il exclut le terme « emploi »", "Il rend « emploi » obligatoire", "Il cherche les synonymes d'emploi", "Il limite la recherche aux offres d'emploi", "Le signe moins exclut un terme."],
  ["Que retient le cours sur l'intention ?", "Un mot-clé = une intention = un type de page", "Un mot-clé = une campagne = un budget", "Une page doit viser toutes les intentions", "L'intention ne compte qu'en SEA", "Se tromper d'intention, c'est ne jamais se positionner."],
  ["Quel outil gratuit de Google donne les volumes de recherche ?", "Google Keyword Planner", "Screaming Frog", "PageSpeed Insights", "Tag Assistant", "Keyword Planner (dans Google Ads). Autres sources : Search Console, Semrush / Ahrefs, suggestions Google."]
],
3: [
  ["Quelle longueur viser pour une balise title ?", "Environ 55 à 60 caractères", "Environ 150 à 160 caractères", "30 caractères maximum", "Environ 300 caractères", "55-60 caractères, mot-clé en tête. 150-160, c'est la meta description."],
  ["Quel est le rôle de la meta description ?", "Elle n'est pas un critère de classement, mais elle joue sur le CTR", "C'est le premier critère de classement", "Elle remplace le H1 pour Google", "Elle sert à bloquer l'indexation", "C'est l'argument de clic dans la SERP."],
  ["Quelle longueur viser pour une meta description ?", "Environ 150 à 160 caractères", "Environ 55 à 60 caractères", "90 caractères maximum", "Environ 500 caractères", "150-160 caractères."],
  ["Combien de H1 sur une page ?", "Un seul", "Un par paragraphe", "Aucun si le title existe", "Autant que de mots-clés", "Un seul H1, puis une hiérarchie H2 / H3 logique."],
  ["Laquelle de ces URL respecte les bonnes pratiques ?", "/isolation-combles", "/Isolation_Combles_2026", "/page?id=482&cat=7", "/ISOLATION%20COMBLES", "Courte, en minuscules, mots séparés par des tirets."],
  ["Que faut-il sur chaque image ?", "Un attribut alt descriptif et un fichier léger", "Un nom du type IMG_0042.jpg", "Une balise noindex", "Un lien vers l'accueil", "L'alt décrit l'image à Google ; le poids influence la vitesse."],
  ["À quoi servent les données structurées schema.org ?", "À obtenir des résultats enrichis (avis, FAQ, produits)", "À accélérer le chargement de la page", "À bloquer l'exploration de la page", "À traduire la page automatiquement", "Elles permettent les résultats enrichis dans la SERP."],
  ["Quelle est la règle pratique de profondeur pour une page stratégique ?", "À 3 clics maximum de l'accueil", "À 1 clic maximum de l'accueil", "À 10 clics maximum de l'accueil", "La profondeur n'a aucune importance", "Toute page stratégique à 3 clics maximum."],
  ["Quelle ancre de lien est la meilleure ?", "« devis isolation des combles »", "« cliquez ici »", "« en savoir plus »", "« lien »", "Ancres descriptives, jamais « cliquez ici »."],
  ["Qu'est-ce qu'une page orpheline ?", "Une page qu'aucun lien interne ne relie au reste du site", "Une page sans balise title", "Une page bloquée par le robots.txt", "Une page sans image", "Règle du maillage : aucune page orpheline."],
  ["À quoi sert le champ sémantique ?", "À prouver que la page traite le sujet en profondeur", "À répéter le mot-clé le plus possible", "À raccourcir la page", "À masquer du texte aux visiteurs", "Les termes associés (laine de verre, soufflage, artisan RGE…) montrent la maîtrise du sujet."],
  ["Que fait le maillage interne ?", "Il guide le robot et distribue l'autorité", "Il augmente le Quality Score", "Il remplace le sitemap.xml", "Il améliore le LCP", "Le maillage guide le robot et distribue l'autorité entre les pages."],
  ["Quel est le problème de <title>Accueil</title> ?", "Il est générique et ne contient aucun mot-clé", "Il est trop long", "Il manque la balise alt", "Il devrait être en majuscules", "Un title doit être unique, descriptif, avec le mot-clé en tête."],
  ["Sur quelle unité Google tronque-t-il réellement le title ?", "Les pixels", "Les mots", "Les syllabes", "Les octets", "On retient 55-60 caractères comme repère, mais la troncature se fait en pixels."]
],
4: [
  ["Quel est le seuil « bon » du LCP ?", "2,5 secondes ou moins", "200 millisecondes ou moins", "0,1 ou moins", "5 secondes ou moins", "LCP ≤ 2,5 s."],
  ["Quel est le seuil « bon » de l'INP ?", "200 millisecondes ou moins", "2,5 secondes ou moins", "0,1 ou moins", "1 seconde ou moins", "INP ≤ 200 ms."],
  ["Quel est le seuil « bon » du CLS ?", "0,1 ou moins", "2,5 ou moins", "200 ou moins", "1 ou moins", "CLS ≤ 0,1 (sans unité)."],
  ["Que mesure le LCP ?", "Le chargement : le plus grand élément visible s'affiche vite", "La réactivité aux clics", "La stabilité visuelle de la page", "Le nombre de pages indexées", "Largest Contentful Paint = chargement."],
  ["Que mesure le CLS ?", "La stabilité : rien ne bouge pendant le chargement", "La vitesse du serveur", "La réactivité aux clics", "Le poids des images", "Cumulative Layout Shift = stabilité visuelle."],
  ["Quel indicateur l'INP a-t-il remplacé en mars 2024 ?", "Le FID", "Le LCP", "Le CLS", "Le CTR", "INP (Interaction to Next Paint) remplace le FID depuis mars 2024."],
  ["Comment les Core Web Vitals sont-ils mesurés ?", "Au 75e percentile des visites réelles", "Sur la moyenne de tests en laboratoire", "Sur la meilleure visite du mois", "Sur la page d'accueil uniquement", "Seuils « bons » mesurés au 75e percentile des visites réelles."],
  ["Comment sortir une page de l'index Google ?", "Avec une balise noindex", "En la bloquant dans le robots.txt", "En la retirant du sitemap.xml", "En ajoutant une balise canonical", "robots.txt bloque l'exploration, pas l'indexation. Pour désindexer : noindex."],
  ["Que fait réellement le robots.txt ?", "Il indique aux robots ce qu'ils peuvent explorer", "Il retire des pages de l'index", "Il liste les URL à découvrir", "Il redirige les anciennes URL", "Bloquer l'exploration ≠ désindexer."],
  ["Quelle redirection pour un déplacement définitif ?", "301", "302", "404", "200", "301 = définitif, les signaux sont transférés. 302 = temporaire."],
  ["À quoi sert la balise canonical ?", "À désigner la version de référence quand plusieurs URL affichent le même contenu", "À interdire l'exploration d'une page", "À traduire une page", "À déclarer le sitemap", "Canonical = la version de référence parmi des doublons."],
  ["Que faire du sitemap.xml ?", "Le déclarer dans la Search Console", "Le bloquer dans le robots.txt", "Le mettre en noindex", "Le rediriger en 302", "Il liste les URL à faire découvrir ; on le déclare dans la Search Console."],
  ["Quelle version d'un site Google indexe-t-il en priorité ?", "La version mobile", "La version ordinateur", "La version la plus rapide", "La version la plus ancienne", "Indexation mobile-first. Et HTTPS est le standard."],
  ["Jusqu'à combien d'URL Screaming Frog est-il gratuit ?", "500", "50", "5 000", "Illimité", "Gratuit jusqu'à 500 URL."],
  ["Lequel de ces outils d'audit est payant ?", "Semrush", "Google Search Console", "PageSpeed Insights", "Screaming Frog jusqu'à 500 URL", "Semrush : mots-clés, positions, concurrents, backlinks, audit de site."],
  ["Quel outil crawle le site pour trouver liens cassés et titles manquants ?", "Screaming Frog", "Google Trends", "Looker Studio", "Keyword Planner", "Screaming Frog : liens cassés, redirections, titles et meta manquants, contenus dupliqués."],
  ["Que signifie E-E-A-T ?", "Expérience, Expertise, Autorité, Fiabilité", "Exploration, Enchère, Annonce, Trafic", "Efficacité, Engagement, Audience, Taux", "Exactitude, Éthique, Accessibilité, Technique", "Experience, Expertise, Authoritativeness, Trust."],
  ["Quel est le pilier central de l'E-E-A-T ?", "La fiabilité (Trust)", "L'expérience", "L'expertise", "L'autorité", "Fiabilité : exactitude, transparence, sécurité."],
  ["Qu'est-ce que l'E-E-A-T, selon le cours ?", "La grille des évaluateurs qualité de Google", "Un réglage technique à activer", "Un score affiché dans la Search Console", "Une balise HTML", "Ce n'est pas un réglage technique."],
  ["Quelle est la position de Google sur le contenu généré par IA ?", "Il évalue la qualité, pas l'outil, mais sanctionne la production de masse sans valeur", "Il interdit tout contenu généré par IA", "Il favorise le contenu généré par IA", "Il ne peut pas détecter les contenus de faible qualité", "La qualité compte, pas l'outil. La production à grande échelle sans valeur ajoutée est sanctionnée."],
  ["Quels outils gratuits suffisent pour un premier audit sérieux ?", "Search Console, Screaming Frog, PageSpeed", "Semrush, Ahrefs, Looker Studio", "Google Ads, GA4, Merchant Center", "Google Trends, Tag Assistant, Keyword Planner", "Trois outils gratuits suffisent pour un premier audit."]
],
5: [
  ["Laquelle de ces phrases décrit le SEA ?", "Visibilité immédiate, mais le trafic s'arrête avec le budget", "Pas de coût au clic, résultats en mois", "Un actif durable et crédible", "Un levier lent mais gratuit", "SEA : visibilité immédiate, coût à chaque clic, terrain de test rapide."],
  ["Quelle chaîne relie la landing page au coût par clic ?", "Landing optimisée, Quality Score en hausse, CPC en baisse", "Landing optimisée, budget en hausse, CPC en hausse", "Landing lente, Quality Score en hausse, CPC en baisse", "Landing optimisée, CTR en baisse, CPC en hausse", "Une meilleure page de destination améliore le Quality Score, donc fait baisser le CPC."],
  ["Quelle est la hiérarchie d'un compte Google Ads ?", "Compte, campagne, groupe d'annonces, annonces et mots-clés", "Campagne, compte, annonces, groupe d'annonces", "Compte, groupe d'annonces, campagne, mots-clés", "Compte, mots-clés, campagne, annonces", "Compte > campagne > groupe d'annonces > annonces et mots-clés."],
  ["À quel niveau règle-t-on le budget quotidien ?", "La campagne", "Le compte", "Le groupe d'annonces", "L'annonce", "Campagne : réseau, objectif, budget quotidien, enchères, zones, langues."],
  ["Que doit contenir un groupe d'annonces ?", "Un thème serré de mots-clés", "Tous les mots-clés du compte", "Une seule annonce et un seul mot-clé, obligatoirement", "Les informations de facturation", "Un thème serré, pour que l'annonce réponde exactement aux mots-clés du groupe."],
  ["Quelle correspondance s'écrit [isolation combles] ?", "Exacte", "Expression", "Large", "Négative", "Crochets = exacte : contrôle maximal, volume réduit."],
  ["Quelle correspondance s'écrit \"isolation combles\" ?", "Expression", "Exacte", "Large", "Négative", "Guillemets = expression : la requête inclut le sens du mot-clé."],
  ["Quelle correspondance le cours conseille-t-il pour démarrer ?", "L'expression", "La large sans négatifs", "L'exacte uniquement", "Aucune, il faut tout tester", "Expression : le bon équilibre pour démarrer."],
  ["Que faut-il associer à la requête large ?", "Des mots-clés négatifs", "Un budget illimité", "Une seule annonce", "Une correspondance exacte identique", "La large apporte du volume, à encadrer par des négatifs."],
  ["À quoi servent les mots-clés négatifs ?", "À protéger le budget des requêtes inutiles", "À augmenter le volume d'impressions", "À améliorer la position moyenne", "À rédiger les annonces", "-gratuit, -emploi, -formation : le réflexe dès le jour 1."],
  ["Combien de titres et de descriptions dans une annonce responsive (RSA) ?", "15 titres de 30 caractères, 4 descriptions de 90", "4 titres de 90 caractères, 15 descriptions de 30", "3 titres de 60 caractères, 2 descriptions de 160", "10 titres de 55 caractères, 5 descriptions de 150", "Jusqu'à 15 titres (30 car.) et 4 descriptions (90 car.), combinés par Google."],
  ["Qu'apportent les composants (liens annexes, accroches, appel, lieu) ?", "Plus de surface et un meilleur CTR", "Un budget quotidien plus élevé", "Une correspondance plus large", "Un taux de conversion garanti", "Plus de surface dans la SERP, donc un meilleur CTR."],
  ["Quelles sont les 3 composantes du Quality Score ?", "Taux de clic attendu, pertinence de l'annonce, expérience sur la page", "Enchère, budget, position", "Impressions, clics, conversions", "Title, meta description, H1", "Les trois dimensions du niveau de qualité."],
  ["Sur quelle échelle le Quality Score est-il noté ?", "De 1 à 10", "De 0 à 100", "De A à F", "De 1 à 5 étoiles", "Niveau de qualité : 1 à 10."],
  ["Que combine l'Ad Rank ?", "L'enchère, la qualité de l'annonce, les seuils, le contexte et les composants", "Uniquement l'enchère", "Le budget quotidien et la zone géographique", "Le nombre de mots-clés du groupe", "L'Ad Rank décide de la position de l'annonce."],
  ["Une annonce avec une enchère plus basse peut-elle passer devant ?", "Oui, si elle est plus pertinente", "Non, l'enchère la plus haute gagne toujours", "Oui, mais seulement le week-end", "Non, sauf en requête large", "Une annonce plus pertinente peut passer devant une enchère plus élevée."],
  ["Quelle stratégie d'enchères pour un lancement ou de la notoriété ?", "Maximiser les clics", "ROAS cible", "CPA cible", "Maximiser les conversions", "Maximiser les clics : lancement, notoriété, collecte des premières données."],
  ["Quand utiliser le CPC manuel ?", "Petits budgets, apprentissage, mots-clés sensibles", "E-commerce avec valeur de conversion", "Conversions régulières et coût par lead connu", "Jamais, il est obsolète", "CPC manuel = contrôle."],
  ["Quand utiliser le CPA cible ?", "Quand les conversions sont régulières et le coût par lead connu", "Au lancement, sans aucune donnée", "Quand on vise seulement le trafic", "Quand le suivi des conversions n'existe pas", "CPA cible = coût maîtrisé."],
  ["Quelle stratégie pour un e-commerce qui remonte la valeur des ventes ?", "ROAS cible", "Maximiser les clics", "CPC manuel", "CPA cible", "ROAS cible : ventes avec valeur de conversion remontée."],
  ["Que faut-il absolument avant de passer aux enchères intelligentes ?", "Des conversions trackées", "Un budget supérieur à 5 000 €", "Au moins 15 groupes d'annonces", "Une campagne Display active", "L'algorithme apprend de ce que tu mesures."],
  ["Que mesure le « score d'optimisation » de Google Ads ?", "L'alignement avec les pratiques Google, pas ta rentabilité", "Le retour sur investissement du compte", "La qualité de tes pages de destination", "Le classement face aux concurrents", "Beaucoup de recommandations élargissent la dépense : on applique, mais on audite."]
],
6: [
  ["Quelle est la formule du CTR ?", "Clics ÷ impressions", "Coût ÷ clics", "Conversions ÷ clics", "CA ÷ dépense", "CTR = clics ÷ impressions. Il mesure l'attractivité de l'annonce."],
  ["Quelle est la formule du CPC ?", "Coût ÷ clics", "Clics ÷ impressions", "Coût ÷ conversions", "Clics ÷ coût", "CPC = coût ÷ clics. C'est le prix du trafic."],
  ["Quelle est la formule du CPA ?", "Coût ÷ conversions", "Coût ÷ clics", "Conversions ÷ clics", "CA ÷ conversions", "CPA = coût ÷ conversions. C'est le prix d'un client."],
  ["Quelle est la formule du ROAS ?", "CA ÷ dépense", "Dépense ÷ CA", "Profit ÷ dépense", "CA ÷ clics", "ROAS = chiffre d'affaires ÷ dépense. Le retour par euro investi."],
  ["Quelle est la formule du taux de conversion ?", "Conversions ÷ clics", "Clics ÷ impressions", "Conversions ÷ impressions", "Clics ÷ conversions", "Taux de conversion = conversions ÷ clics. Il diagnostique la landing et l'offre."],
  ["Le CTR est faible. Où est le problème en priorité ?", "L'annonce", "La landing page", "Le tracking", "Le budget", "CTR faible = annonce."],
  ["Bon CTR, mais taux de conversion faible. Où chercher ?", "La landing page et l'offre", "Les titres de l'annonce", "Les mots-clés négatifs", "Le robots.txt", "Conversion faible = landing."],
  ["Le CPA est trop élevé. Que faut-il regarder ?", "L'annonce et la landing, les deux", "Uniquement le budget quotidien", "Uniquement les impressions", "Uniquement la position moyenne", "CPA élevé = les deux maillons."],
  ["Objectif : 40 ventes, taux de conversion 2 %. Combien de clics faut-il ?", "2 000", "800", "80", "20 000", "40 ÷ 0,02 = 2 000 clics."],
  ["2 000 clics à 0,60 € : quel budget mensuel ?", "1 200 €", "3 333 €", "600 €", "12 000 €", "2 000 × 0,60 = 1 200 €."],
  ["Dépense 1 200 €, chiffre d'affaires 3 200 € : quel ROAS ?", "Environ 2,7", "Environ 0,4", "Environ 1,7", "Environ 3,2", "3 200 ÷ 1 200 ≈ 2,7."],
  ["Dépense 1 200 €, CA 3 200 €, marge brute 50 % : quel ROI ?", "Environ +33 %", "Environ +167 %", "Environ +50 %", "Environ −33 %", "Marge 1 600 € − 1 200 € = 400 € de profit ; 400 ÷ 1 200 ≈ +33 %."],
  ["Dans l'exemple du cours, que devient le ROI si la conversion tombe à 1 % ?", "Environ −33 %", "Environ +33 %", "Environ 0 %", "Environ +16 %", "20 ventes, CA 1 600 €, marge 800 € − 1 200 € = −400 € ; ROI ≈ −33 %."],
  ["Quelle part du budget réserver aux tests ?", "10 à 15 %", "1 à 2 %", "40 à 50 %", "Aucune", "On répartit par campagne, avec 10 à 15 % réservés aux tests."],
  ["Par quel outil pose-t-on la balise de conversion ?", "Google Tag Manager", "Google Trends", "Screaming Frog", "Merchant Center", "Via Google Tag Manager : ventes, leads, appels."],
  ["Qu'est-ce que le GCLID ?", "L'identifiant de clic ajouté par l'auto-tagging de Google Ads", "Un type de campagne Display", "Un indicateur de vitesse", "Une balise de données structurées", "GCLID automatique côté Google Ads ; UTM sur tous les autres liens."],
  ["À quoi servent Tag Assistant et le mode aperçu ?", "À vérifier que chaque conversion se déclenche une fois, au bon moment", "À rédiger les annonces", "À estimer les volumes de recherche", "À crawler le site", "C'est le contrôle qualité du tracking."],
  ["Que montre l'étage 1 « Business » du tableau de bord ?", "Conversions, CA, CPA, ROAS", "Quality Score, termes de recherche, pages lentes", "Trafic organique vs payant, positions, CTR", "Liens cassés et erreurs 404", "La vue direction : est-ce rentable ?"],
  ["Quel étage du tableau de bord répond à « quoi corriger ? »", "Le diagnostic (étage 3)", "Le business (étage 1)", "L'acquisition (étage 2)", "Aucun", "Étage 3 : Quality Score, termes de recherche, pages lentes."],
  ["Quel outil gratuit assemble les données dans un tableau de bord ?", "Looker Studio", "Screaming Frog", "Tag Assistant", "Google Trends", "Looker Studio, gratuit, avec connecteurs Google natifs."],
  ["Quelle est la règle de base du test & learn ?", "Une seule variable à la fois", "Tout changer en même temps pour aller vite", "Conclure dès le deuxième jour", "Ne jamais arrêter une version", "Une variable, deux versions en parallèle."],
  ["Quel est l'ordre du test & learn ?", "Hypothèse, test, lecture, décision", "Test, hypothèse, décision, lecture", "Décision, test, lecture, hypothèse", "Lecture, hypothèse, test, décision", "Je suppose, je compare, j'attends, je tranche."],
  ["Que dit le cours sur la lecture d'un test ?", "Attendre assez de données : pas de verdict à J+2", "Conclure dès les 10 premiers clics", "Arrêter le test au premier résultat négatif", "Ne regarder que le CTR", "Étape « Lecture » : j'attends."],
  ["Quels outils pour suivre les KPIs SEO ?", "Search Console et GA4", "Merchant Center et YouTube Studio", "Keyword Planner seul", "Tag Assistant et Google Trends", "Positions, impressions et clics organiques, CTR organique, pages indexées, trafic et conversions."]
],
7: [
  ["Quel est l'outil central du SEO local ?", "La fiche Google Business Profile", "Le flux Merchant Center", "Les balises hreflang", "Performance Max", "Fiche complète : catégories, horaires, photos, posts."],
  ["Que faut-il garder identique partout en SEO local ?", "Le nom, l'adresse et le téléphone", "Le budget, l'enchère et la zone", "Le title, la meta et le H1", "Les photos et les vidéos", "Nom, adresse, téléphone identiques partout."],
  ["Que faire des avis clients en SEO local ?", "En obtenir régulièrement et y répondre", "Les supprimer s'ils sont négatifs", "Les rédiger soi-même", "Les ignorer, ils ne comptent pas", "Avis clients : en obtenir régulièrement et y répondre."],
  ["À quoi servent les balises hreflang ?", "À servir la bonne langue et le bon pays pour chaque version", "À accélérer le site à l'étranger", "À bloquer l'indexation des pages étrangères", "À traduire automatiquement le contenu", "hreflang = la bonne version pour le bon marché."],
  ["Quelles structures possibles pour un site international ?", "Domaine pays (.de), sous-dossier (/de/) ou sous-domaine (de.)", "Uniquement un site par pays", "Uniquement une traduction automatique", "Un paramètre ?lang= dans chaque URL, obligatoirement", "Trois options : .de, /de/ ou de."],
  ["Que signifie « localiser ≠ traduire » ?", "Les mots-clés changent d'un pays à l'autre", "Il faut traduire mot à mot", "Il suffit de changer la devise", "Il faut héberger le site à l'étranger", "On part des requêtes de la cible, pas d'une traduction de son site."],
  ["Quel moteur domine en Chine ?", "Baidu", "Naver", "Google", "Bing", "Baidu en Chine, Naver en Corée du Sud."],
  ["Quel est le rôle du réseau Display ?", "Notoriété à CPM bas et remarketing", "Capter une demande déjà exprimée", "Afficher des fiches produit avec prix", "Répondre aux requêtes locales", "Bannières sur des millions de sites et d'applications."],
  ["Quelle est la durée d'un bumper YouTube ?", "6 secondes", "15 secondes", "30 secondes", "3 secondes", "Formats YouTube : in-stream désactivable, bumper de 6 s, in-feed."],
  ["D'où viennent les fiches produit des campagnes Shopping ?", "Du flux Merchant Center", "De la Search Console", "Du sitemap.xml", "De Google Business Profile", "Fiches produit (image, prix, marchand) issues du flux Merchant Center."],
  ["Qu'est-ce que Performance Max ?", "Une campagne sur tous les inventaires Google, pilotée par l'IA", "Un outil d'audit de vitesse", "Une stratégie d'enchères manuelle", "Un format d'annonce textuelle", "Une campagne, tous les inventaires, pilotée par l'IA à partir de tes objectifs de conversion."],
  ["Complète : « Le Search… »", "capte la demande", "crée la demande", "convertit la demande", "remplace la demande", "Le Search capte la demande ; Display et YouTube la créent ; Shopping la convertit."],
  ["Quel risque les AI Overviews font-ils peser sur le SEO ?", "Moins de clics sur certaines requêtes informationnelles", "La disparition des annonces", "La fin de l'indexation mobile", "L'interdiction des données structurées", "L'enjeu devient d'être cité comme source."],
  ["Que peuvent faire les éditeurs face aux fonctionnalités génératives ?", "Refuser l'affichage via la Search Console", "Payer pour y apparaître en premier", "Rien du tout", "Bloquer Google avec une balise canonical", "Possibilité de refuser l'affichage dans les fonctionnalités génératives via la Search Console."],
  ["Comment maximiser ses chances d'être cité par l'IA (GEO) ?", "Contenus structurés, faits sourcés, E-E-A-T, données structurées", "Bourrage de mots-clés et liens achetés", "Pages très courtes sans sources", "Bloquer Googlebot dans le robots.txt", "GEO : être la source que l'IA cite."],
  ["Qu'est-ce que le cloaking ?", "Montrer un contenu à Google et un autre à l'humain", "Cacher son budget aux concurrents", "Compresser les images", "Regrouper des mots-clés par thème", "Technique black hat, interdite par Google."],
  ["Quels sont les risques du black hat ?", "Action manuelle, désindexation, chute du trafic", "Une hausse du CPC", "Une baisse du Quality Score uniquement", "Aucun, tant que ça fonctionne", "Une pénalité peut effacer des années de travail."],
  ["Laquelle de ces pratiques est white hat ?", "Gagner des liens éditoriaux par des RP digitales", "Acheter des liens en masse", "Publier 1 000 pages générées sans relecture", "Répéter le mot-clé 50 fois par page", "White hat : contenus utiles, liens gagnés, technique propre, données structurées honnêtes."],
  ["Où suivre les annonces officielles de mises à jour Google ?", "Le Search Central Blog", "Le Centre de transparence publicitaire", "Google Trends", "Looker Studio", "Search Central Blog : annonces officielles et état des mises à jour."],
  ["Quel outil montre les annonces actives de tes concurrents ?", "Le Centre de transparence publicitaire", "Google Trends", "PageSpeed Insights", "La Search Console", "Centre de transparence : les annonces actives des concurrents sur Google."],
  ["Quelle routine de veille le cours recommande-t-il ?", "30 minutes par semaine : une alerte, un tableau, une décision", "2 heures par jour sur les réseaux sociaux", "Une fois par an, avant le bilan", "Uniquement quand le trafic chute", "La veille n'a de valeur que si elle débouche sur une action."],
  ["Quelle réponse le module donne-t-il à la question centrale (SEO ou tout miser sur le SEA) ?", "SEO et SEA se nourrissent ; l'IA change la forme de la SERP, pas le besoin d'être la meilleure réponse", "Il faut abandonner le SEO au profit du SEA", "Il faut abandonner le SEA au profit du SEO", "L'IA rend les deux leviers inutiles", "Données de requêtes, Quality Score et pages de destination relient les deux leviers."]
]
},

/* ───────────── Cartes : [question de cours, réponse] ───────────── */
cards: {
1: [
  ["Cite les 4 étapes entre une page et la page de résultats.", "<ol><li><b>Exploration</b> (crawl)</li><li><b>Indexation</b> (index)</li><li><b>Classement</b> (ranking)</li><li><b>Affichage</b> (SERP)</li></ol>"],
  ["Quels sont les 3 piliers du SEO, et quelle question pose chacun ?", "<ul><li><b>Technique :</b> le site est-il accessible et rapide ?</li><li><b>Contenu :</b> répond-il vraiment à la recherche ?</li><li><b>Popularité :</b> est-il recommandé par d'autres ?</li></ul>Fil conducteur : l'expérience utilisateur."],
  ["Cite les 6 grandes mises à jour Google et ce qu'elles visent.", "<ul><li>2011 <b>Panda</b> : contenus pauvres ou dupliqués</li><li>2012 <b>Penguin</b> : liens artificiels</li><li>2015 <b>RankBrain</b> : machine learning pour interpréter les requêtes</li><li>2019 <b>BERT</b> : langage naturel</li><li>2021 <b>Page Experience</b> : Core Web Vitals</li><li>2022 <b>Helpful Content</b> : contenu écrit pour les humains</li></ul>"],
  ["Que s'est-il passé le 22 juillet 2026 ?", "AI Overviews et AI Mode arrivent dans la recherche Google en France, deux ans après leur lancement mondial. La SERP mêle réponses IA, annonces, local, Shopping et vidéos."],
  ["Quelle différence entre robots.txt et sitemap.xml ?", "Le <b>robots.txt</b> indique aux robots où ne pas aller. Le <b>sitemap.xml</b> liste les URL à faire découvrir (à déclarer dans la Search Console)."],
  ["Quelle est la direction commune de toutes les mises à jour Google ?", "Chaque mise à jour récompense ce qui sert l'utilisateur et pénalise les raccourcis."],
  ["Pourquoi le SEO a-t-il besoin du SEA ?", "Le SEO est un actif durable mais lent : on parle en mois, pas en jours. Le SEA apporte la visibilité immédiate."],
  ["Sur quels critères l'algorithme classe-t-il les pages ?", "Pertinence, qualité, expérience, popularité."]
],
2: [
  ["Cite les 4 intentions de recherche et la page attendue pour chacune.", "<ul><li><b>Informationnelle :</b> guide, tutoriel, FAQ</li><li><b>Navigationnelle :</b> page officielle d'une marque ou d'un site</li><li><b>Commerciale :</b> comparatif, avis, test</li><li><b>Transactionnelle :</b> page service, prix, formulaire</li></ul>"],
  ["Quelle est la règle d'or des mots-clés ?", "Un mot-clé = une intention = un type de page. Se tromper d'intention, c'est ne jamais se positionner."],
  ["Quels sont les 4 critères pour choisir un mot-clé ?", "<ul><li><b>Volume :</b> combien de recherches par mois ?</li><li><b>Difficulté :</b> qui occupe déjà le top 10 ?</li><li><b>Intention :</b> quelle page Google attend-il ?</li><li><b>Valeur business :</b> ce trafic peut-il convertir ?</li></ul>"],
  ["Qu'est-ce que la longue traîne et pourquoi est-elle utile ?", "Des requêtes longues et précises (« isolation combles perdus prix montpellier ») : peu de volume, mais intention claire, concurrence faible et visiteurs mieux qualifiés. C'est souvent là qu'une PME gagne."],
  ["Cite les 6 opérateurs de recherche Google du cours.", "<ul><li><code>site:</code> pages indexées d'un site</li><li><code>\"…\"</code> expression exacte</li><li><code>-terme</code> exclut un terme</li><li><code>intitle:</code> mot dans le titre</li><li><code>filetype:</code> type de fichier</li><li><code>OR</code> l'un ou l'autre</li></ul>"],
  ["Quels outils pour trouver des mots-clés ?", "Google Keyword Planner, Search Console, Semrush / Ahrefs, suggestions Google et « Autres questions posées »."],
  ["Que doit contenir le bloc « mots-clés » de l'audit (TD) ?", "20 à 30 requêtes avec, pour chacune : volume, intention, difficulté et page cible."]
],
3: [
  ["Cite les 6 éléments d'une page optimisée.", "<ol><li>Balise title</li><li>Meta description</li><li>H1 + Hn</li><li>URL</li><li>Images (alt)</li><li>Données structurées</li></ol>"],
  ["Quelles sont les règles de la balise title ?", "Unique, mot-clé en tête, environ 55 à 60 caractères (Google tronque en pixels). C'est le titre cliquable dans la SERP."],
  ["À quoi sert la meta description et quelle longueur ?", "Environ 150 à 160 caractères. Ce n'est pas un critère de classement, mais elle joue sur le CTR : c'est l'argument de clic."],
  ["Quelle est la règle des titres H1 et Hn ?", "Un seul H1 par page, puis une hiérarchie H2 / H3 logique."],
  ["Quelles sont les 3 règles du maillage interne ?", "<ul><li>Toute page stratégique à 3 clics maximum de l'accueil</li><li>Ancres descriptives, jamais « cliquez ici »</li><li>Aucune page orpheline</li></ul>"],
  ["Qu'est-ce que le champ sémantique et à quoi sert-il ?", "L'ensemble des termes associés au sujet (pour « isolation des combles » : laine de verre, soufflage, combles perdus, artisan RGE…). Il prouve à Google que la page traite le sujet en profondeur."],
  ["À quoi servent les données structurées ?", "Balisage schema.org qui permet les résultats enrichis dans la SERP : avis, FAQ, produits."],
  ["Quelles erreurs fallait-il trouver dans le code « Accueil » ?", "<ul><li>Title générique « Accueil »</li><li>Pas de meta description</li><li>H1 sans mot-clé</li><li>H2 fermé par &lt;/h1&gt;</li><li>Image sans alt, nom de fichier non descriptif</li><li>Ancre « cliquez ici » sur un lien vide</li><li>Deux H1</li></ul>"]
],
4: [
  ["Cite les 3 Core Web Vitals avec leur seuil.", "<ul><li><b>LCP ≤ 2,5 s</b> : chargement</li><li><b>INP ≤ 200 ms</b> : réactivité</li><li><b>CLS ≤ 0,1</b> : stabilité</li></ul>Mesurés au 75<sup>e</sup> percentile des visites réelles."],
  ["Quelle différence entre robots.txt et noindex ?", "Le <b>robots.txt</b> bloque l'exploration, pas l'indexation. Pour sortir une page de Google, il faut la balise <b>noindex</b>."],
  ["Quelle différence entre une redirection 301 et 302 ?", "<b>301</b> = déplacement définitif, les signaux sont transférés. <b>302</b> = temporaire."],
  ["À quoi sert la balise canonical ?", "Elle désigne la version de référence quand plusieurs URL affichent le même contenu."],
  ["Cite les 6 points de la check-list d'indexation.", "<ol><li>robots.txt</li><li>Balise noindex</li><li>sitemap.xml</li><li>Canonical</li><li>Redirections (301 / 302)</li><li>Mobile et HTTPS</li></ol>"],
  ["Cite les 4 outils de l'audit SEO et leur rôle.", "<ul><li><b>Search Console</b> (gratuit) : requêtes, clics, positions, indexation</li><li><b>Screaming Frog</b> (gratuit ≤ 500 URL) : crawl, liens cassés, titles manquants</li><li><b>PageSpeed Insights</b> (gratuit) : Core Web Vitals</li><li><b>Semrush</b> (payant) : mots-clés, concurrents, backlinks</li></ul>"],
  ["Que signifie E-E-A-T ?", "<ul><li><b>Expérience :</b> vécu réel du sujet</li><li><b>Expertise :</b> compétence de l'auteur</li><li><b>Autorité :</b> reconnaissance par d'autres sources</li><li><b>Fiabilité :</b> exactitude, transparence, sécurité (pilier central)</li></ul>C'est la grille des évaluateurs qualité de Google, pas un réglage technique."],
  ["Quelles sont les 3 questions du test « people-first » ?", "<ul><li>Le contenu apporte-t-il une information originale ?</li><li>Le visiteur repart-il satisfait, sans chercher ailleurs ?</li><li>Est-il écrit pour un public, pas pour le moteur ?</li></ul>"],
  ["Que pense Google du contenu généré par IA ?", "Il évalue la qualité du contenu, pas l'outil qui l'a produit. Mais il sanctionne la production de masse sans valeur ajoutée."],
  ["Pourquoi la vitesse compte-t-elle ?", "Elle ne fait pas ranker un mauvais contenu, mais une page lente perd ses visiteurs, en SEO comme en SEA (elle pèse aussi sur le Quality Score)."]
],
5: [
  ["Compare SEO et SEA en 3 points chacun.", "<b>SEO :</b> pas de coût au clic mais un investissement ; résultats en mois, actif durable ; crédibilité.<br><b>SEA :</b> visibilité immédiate ; coût à chaque clic, le trafic s'arrête avec le budget ; terrain de test rapide."],
  ["Quelle chaîne relie la landing page au CPC ?", "Landing optimisée (SEO, vitesse, pertinence) → Quality Score en hausse → CPC en baisse."],
  ["Cite les 4 niveaux d'un compte Google Ads et ce qu'on y règle.", "<ul><li><b>Compte :</b> identité, facturation, accès</li><li><b>Campagne :</b> réseau, objectif, budget quotidien, enchères, zones, langues</li><li><b>Groupe d'annonces :</b> un thème serré de mots-clés</li><li><b>Annonces et mots-clés</b></li></ul>"],
  ["Cite les 3 types de correspondance avec leur syntaxe.", "<ul><li><b>Exacte</b> <code>[mot-clé]</code> : même sens, contrôle maximal, volume réduit</li><li><b>Expression</b> <code>\"mot-clé\"</code> : inclut le sens, bon équilibre pour démarrer</li><li><b>Large</b> <code>mot-clé</code> : requêtes liées, volume, à encadrer par des négatifs</li></ul>"],
  ["À quoi servent les mots-clés négatifs ? Donne 3 exemples.", "À exclure les requêtes inutiles et protéger le budget dès le jour 1. Exemples : -gratuit, -emploi, -formation."],
  ["Quels sont les chiffres d'une annonce responsive (RSA) ?", "Jusqu'à 15 titres de 30 caractères et 4 descriptions de 90 caractères, combinés par Google."],
  ["Que sont les composants d'annonce ?", "Liens annexes, accroches, appel, lieu. Ils donnent plus de surface à l'annonce et un meilleur CTR."],
  ["Quelles sont les 3 composantes du Quality Score ?", "<ol><li>Taux de clic attendu</li><li>Pertinence de l'annonce</li><li>Expérience sur la page de destination</li></ol>Noté de 1 à 10."],
  ["Que combine l'Ad Rank, et que décide-t-il ?", "Il décide de la position de l'annonce. Il combine l'enchère, la qualité de l'annonce, les seuils, le contexte de la recherche et l'impact des composants."],
  ["Associe chaque objectif à sa stratégie d'enchères.", "<ul><li>Trafic → <b>Maximiser les clics</b></li><li>Contrôle → <b>CPC manuel</b></li><li>Leads / ventes → <b>Maximiser les conversions</b></li><li>Coût maîtrisé → <b>CPA cible</b></li><li>E-commerce → <b>ROAS cible</b></li></ul>"],
  ["Faut-il suivre les recommandations de Google Ads ?", "On applique, mais on audite. Le score d'optimisation mesure l'alignement avec les pratiques Google, pas ta rentabilité, et beaucoup de recommandations élargissent la dépense."]
],
6: [
  ["Cite les 6 KPIs SEA avec leur formule.", "<ul><li><b>Impressions</b> : nombre d'affichages</li><li><b>CTR</b> = clics ÷ impressions</li><li><b>CPC</b> = coût ÷ clics</li><li><b>Taux de conversion</b> = conversions ÷ clics</li><li><b>CPA</b> = coût ÷ conversions</li><li><b>ROAS</b> = CA ÷ dépense</li></ul>"],
  ["Comment « lire la chaîne » des KPIs ?", "CTR faible = problème d'annonce. Conversion faible = problème de landing. CPA élevé = les deux."],
  ["Quels KPIs suivre côté SEO ?", "Positions moyennes, impressions et clics organiques, CTR organique, pages indexées, trafic organique et conversions. Outils : Search Console + GA4."],
  ["Quelles sont les 4 étapes du budget à rebours ?", "<ol><li><b>Partir de l'objectif</b> (ex. 40 ventes)</li><li><b>Remonter la chaîne</b> (40 ÷ 2 % = 2 000 clics)</li><li><b>Chiffrer</b> (2 000 × 0,60 € = 1 200 €)</li><li><b>Répartir</b> par campagne, avec 10 à 15 % pour les tests</li></ol>"],
  ["Refais le calcul du ROI de l'exemple du cours.", "Dépense 1 200 € → 2 000 clics → 40 ventes → CA 3 200 €.<br>ROAS = 3 200 ÷ 1 200 ≈ 2,7.<br>Marge 50 % : 1 600 − 1 200 = 400 € de profit.<br>ROI = 400 ÷ 1 200 ≈ +33 %."],
  ["Quels sont les 4 prérequis de tracking avant de dépenser ?", "<ol><li>Balise de conversion (via Google Tag Manager)</li><li>GA4 lié à Google Ads</li><li>Auto-tagging (GCLID) et UTM</li><li>Contrôle qualité (Tag Assistant, mode aperçu)</li></ol>"],
  ["Décris le tableau de bord en 3 étages.", "<ul><li><b>Business :</b> conversions, CA, CPA, ROAS (est-ce rentable ?)</li><li><b>Acquisition :</b> trafic organique vs payant, positions, CTR (d'où vient la performance ?)</li><li><b>Diagnostic :</b> Quality Score, termes de recherche, pages lentes (quoi corriger ?)</li></ul>Assemblage : Looker Studio."],
  ["Quelles sont les 4 étapes du test & learn ?", "<ol><li><b>Hypothèse :</b> je suppose</li><li><b>Test :</b> je compare (une variable, deux versions)</li><li><b>Lecture :</b> j'attends assez de données</li><li><b>Décision :</b> je tranche, puis nouveau test</li></ol>"],
  ["Sur quels terrains peut-on tester ?", "Titres d'annonces (RSA), pages de destination, stratégies d'enchères (expériences Google Ads), balises title en SEO."],
  ["Quelle différence entre ROAS et ROI ?", "Le <b>ROAS</b> compare le chiffre d'affaires à la dépense (CA ÷ dépense). Le <b>ROI</b> compare le profit à la dépense : (marge − dépense) ÷ dépense. Un ROAS de 2,7 peut cacher un ROI faible si la marge est basse."]
],
7: [
  ["Cite les 4 leviers du SEO local.", "<ul><li>Fiche Google Business Profile complète</li><li>Avis clients : en obtenir et y répondre</li><li>Nom, adresse, téléphone identiques partout</li><li>Pages locales sur le site (ville, zone)</li></ul>"],
  ["Cite les 4 points du SEO international.", "<ul><li>Balises hreflang</li><li>Structure : .de, /de/ ou de.</li><li>Localiser ≠ traduire</li><li>Google n'est pas leader partout (Baidu, Naver)</li></ul>"],
  ["Cite les 4 réseaux Google au-delà du Search et leur rôle.", "<ul><li><b>Display :</b> notoriété à CPM bas, remarketing</li><li><b>YouTube :</b> notoriété et considération</li><li><b>Shopping :</b> fiches produit, intention d'achat forte</li><li><b>Performance Max :</b> tous les inventaires, pilotée par l'IA</li></ul>"],
  ["Complète : le Search…, Display et YouTube…, Shopping…", "Le Search <b>capte</b> la demande ; Display et YouTube la <b>créent</b> ; Shopping la <b>convertit</b>."],
  ["Que change la recherche générative pour le SEO, le SEA et les éditeurs ?", "<ul><li><b>SEO :</b> moins de clics sur certaines requêtes informationnelles, il faut être cité comme source</li><li><b>SEA :</b> Google teste des emplacements publicitaires dans les expériences IA</li><li><b>Éditeurs :</b> possibilité de refuser l'affichage via la Search Console</li></ul>"],
  ["Qu'est-ce que le GEO et comment être cité ?", "Optimiser pour être la source que l'IA cite : contenus structurés, faits sourcés, E-E-A-T, données structurées."],
  ["Cite 5 techniques black hat et leurs risques.", "Cloaking, bourrage de mots-clés, liens artificiels achetés ou échangés, contenu produit à grande échelle sans valeur, abus de réputation d'un site tiers.<br><b>Risques :</b> action manuelle, désindexation, chute du trafic."],
  ["Cite 4 pratiques white hat.", "Contenus utiles et originaux, liens éditoriaux gagnés (RP digitales, partenariats), technique propre et UX soignée, données structurées honnêtes. Plus lent, mais les acquis restent."],
  ["Cite 5 outils de veille et la routine conseillée.", "Search Central Blog, Google Trends, Centre de transparence publicitaire, Semrush / Ahrefs, Abondance et WebRankInfo.<br><b>Routine :</b> 30 minutes par semaine : une alerte, un tableau, une décision."],
  ["Quelle est la question centrale du module et sa réponse ?", "« À l'heure des réponses générées par l'IA, faut-il encore investir dans le SEO ou tout miser sur le SEA ? »<br>SEO et SEA se nourrissent (données de requêtes, Quality Score, pages de destination). L'IA change la forme de la SERP, pas le besoin d'être la meilleure réponse."],
  ["Quelles sont les 5 idées à emporter du module ?", "<ol><li>Google explore, indexe et classe : la technique ouvre la porte, le contenu fait la différence</li><li>Un mot-clé, une intention, une page</li><li>Le SEA achète l'immédiateté et des données ; le SEO construit un actif durable</li><li>Un budget se calcule, une campagne se pilote, un résultat se mesure</li><li>La veille et l'éthique protègent la stratégie</li></ol>"]
]
},

/* ───────────── Entraînements de classement ───────────── */
drills: {
  intentions: {
    name: "Intentions de recherche", ask: "Quelle est l'intention de cette requête ?", mono: true,
    classes: ["Informationnelle", "Navigationnelle", "Commerciale", "Transactionnelle"],
    items: [
      ["comment isoler ses combles", 0], ["idrac montpellier", 1], ["meilleure pompe à chaleur avis", 2], ["devis isolation combles montpellier", 3],
      ["qu'est-ce que le CLS", 0], ["connexion google ads", 1], ["comparatif aspirateur robot 2026", 2], ["acheter baskets running taille 42", 3],
      ["pourquoi mon pain ne lève pas", 0], ["semrush vs ahrefs", 2], ["réserver table restaurant montpellier ce soir", 3], ["espace client edf", 1],
      ["tuto installer google tag manager", 0], ["top logiciels crm pour pme", 2], ["youtube", 1], ["code promo fnac", 3],
      ["acheter billet train paris lyon", 3], ["avis iphone 17", 2], ["définition taux de conversion", 0], ["leboncoin", 1],
      ["commander pizza livraison sète", 3], ["quelle pompe à chaleur choisir", 2], ["site officiel impôts", 1], ["comment calculer un ROAS", 0]
    ]
  },
  algos: {
    name: "Mises à jour Google", ask: "De quelle mise à jour s'agit-il ?",
    classes: ["Panda", "Penguin", "RankBrain", "BERT", "Page Experience", "Helpful Content"],
    items: [
      ["Pénalise les contenus pauvres ou dupliqués", 0], ["Cible les liens artificiels", 1], ["Le machine learning interprète les requêtes", 2],
      ["Comprend le langage naturel", 3], ["Prend en compte les Core Web Vitals", 4], ["Valorise le contenu écrit pour les humains", 5],
      ["Sortie en 2011", 0], ["Sortie en 2012", 1], ["Sortie en 2015", 2], ["Sortie en 2019", 3], ["Sortie en 2021", 4], ["Sortie en 2022", 5]
    ]
  },
  encheres: {
    name: "Stratégies d'enchères", ask: "Quelle stratégie d'enchères choisir ?",
    classes: ["Maximiser les clics", "CPC manuel", "Maximiser les conversions", "CPA cible", "ROAS cible"],
    items: [
      ["Lancement d'un nouveau site : aucune donnée, on veut du trafic", 0],
      ["Petit budget, on veut garder la main mot-clé par mot-clé", 1],
      ["Le suivi des conversions vient d'être installé, on veut plus de leads", 2],
      ["Les leads arrivent régulièrement et on sait qu'un lead ne doit pas coûter plus de 25 €", 3],
      ["Boutique en ligne qui remonte le montant de chaque commande", 4],
      ["Campagne de notoriété pour collecter les premières données", 0],
      ["Mots-clés sensibles, phase d'apprentissage", 1],
      ["E-commerce : viser 4 € de chiffre d'affaires par euro dépensé", 4],
      ["Conversions régulières, coût par lead connu", 3],
      ["Objectif ventes, tracking prêt, mais pas encore de coût cible connu", 2]
    ]
  },
  chaine: {
    name: "Diagnostic par les KPIs", ask: "Quel maillon faut-il corriger en priorité ?",
    classes: ["L'annonce", "La landing et l'offre", "Les deux", "Le tracking"],
    items: [
      ["Beaucoup d'impressions, mais un CTR de 0,8 %", 0],
      ["CTR de 9 %, mais taux de conversion de 0,3 %", 1],
      ["CPA deux fois trop élevé, avec un CTR et un taux de conversion médiocres", 2],
      ["Les clics arrivent, mais la page est lente et le formulaire introuvable", 1],
      ["L'annonce ne reprend pas les mots de la requête, peu de clics", 0],
      ["Des commandes arrivent, mais Google Ads affiche zéro conversion", 3],
      ["Les enchères intelligentes n'apprennent rien : aucune conversion n'est mesurée", 3],
      ["Bonne position, mais personne ne clique sur le titre", 0],
      ["Chaque conversion est comptée deux fois dans les rapports", 3]
    ]
  },
  reseaux: {
    name: "Réseaux Google Ads", ask: "Quel type de campagne ?",
    classes: ["Search", "Display", "YouTube", "Shopping", "Performance Max"],
    items: [
      ["Capter une demande déjà exprimée dans le moteur", 0],
      ["Bannières sur des millions de sites et d'applications", 1],
      ["Bumper de 6 secondes", 2],
      ["Fiches produit issues du flux Merchant Center", 3],
      ["Une campagne, tous les inventaires Google, pilotée par l'IA", 4],
      ["Notoriété à CPM bas et remarketing", 1],
      ["In-stream désactivable", 2],
      ["Image, prix et marchand affichés : intention d'achat forte", 3],
      ["Annonces textuelles déclenchées par des mots-clés", 0]
    ]
  }
},

/* Exercice « trouve les erreurs » : [ligne, 1 si erreur, explication] */
code: {
  lines: [
    ["<head>", 0],
    ["  <title>Accueil</title>", 1, "Title générique : il doit être unique, avec le mot-clé en tête, sur 55 à 60 caractères."],
    ["</head>", 0],
    ["<body>", 0],
    ["  <h1>Bienvenue sur notre site</h1>", 1, "H1 sans mot-clé : il n'annonce pas le sujet de la page."],
    ["  <h2>Nos services</h1>", 1, "Balise mal fermée : un <h2> ouvert, un </h1> fermé."],
    ["  <img src=\"IMG_0042.jpg\">", 1, "Image sans attribut alt, et nom de fichier non descriptif."],
    ["  <p>Pour un devis, <a href=\"#\">cliquez ici</a></p>", 1, "Ancre « cliquez ici » non descriptive, sur un lien vide (href=\"#\")."],
    ["  <h1>Contactez-nous</h1>", 1, "Deuxième H1 : il n'en faut qu'un seul par page."],
    ["</body>", 0]
  ],
  hidden: "Erreur invisible : il n'y a aucune meta description dans le <head>.",
  fix: [
    ["title", "Isolation des combles à Montpellier | Devis gratuit en 48 h"],
    ["h1", "Isolation des combles à Montpellier"],
    ["meta description", "Isolation des combles perdus par soufflage. Artisan RGE, aides déduites du devis. Étude gratuite sous 48 h."]
  ]
},

/* ───────────── Cas pratiques (entraînement au cas de spécialisation) ───────────── */
cases: [
{
  id: 1, name: "Maison Clarté", tag: "E-commerce · luminaires design",
  pitch: "Maison Clarté vend des luminaires design en ligne depuis Montpellier. La dirigeante veut 60 ventes par mois grâce à Google Ads et un trafic naturel qui décolle enfin.",
  data: [
    ["Search Console", "1 400 URL connues, 380 indexées. Position moyenne 18 sur « suspension luminaire design ». CTR organique 1,1 %."],
    ["PageSpeed (mobile)", "LCP 4,8 s · INP 180 ms · CLS 0,05."],
    ["Screaming Frog", "60 % des fiches produit partagent le title « Maison Clarté – Boutique ». Aucune meta description. Les filtres (couleur, prix) créent des URL en double, sans canonical."],
    ["Contenu", "Descriptions copiées du fabricant. Ni blog ni guide d'achat. Pas de données structurées."],
    ["Business", "Panier moyen 120 € · marge brute 40 % · taux de conversion 1,5 % · CPC moyen estimé 0,70 € (Keyword Planner)."]
  ],
  sol: {
    diag: [
      "<b>Indexation :</b> 380 URL indexées sur 1 400 (27 %). Les trois quarts du catalogue n'existent pas pour Google. Causes probables : doublons créés par les filtres sans canonical et descriptions dupliquées.",
      "<b>Vitesse :</b> LCP à 4,8 s, au-dessus du seuil de 2,5 s (INP et CLS sont bons). Pénalisant en SEO comme en SEA.",
      "<b>On-page :</b> title identique sur 60 % des fiches et aucune meta description. Google ne distingue pas les pages, le CTR organique reste à 1,1 %.",
      "<b>Contenu :</b> descriptions copiées (contenu dupliqué, logique Panda), aucun contenu pour l'intention commerciale, pas de données structurées. Résultat : position 18, donc page 2."
    ],
    recos: [
      "<b>Rendre le catalogue indexable :</b> canonical sur les URL de filtres, noindex sur les facettes inutiles, sitemap.xml propre déclaré dans la Search Console. <i>Indicateur : pages indexées, de 380 à plus de 1 000 en 3 mois.</i>",
      "<b>Réécrire les 50 fiches prioritaires :</b> title unique (mot-clé en tête, 55-60 caractères), meta description (150-160), description originale, données structurées Produit. <i>Indicateur : CTR organique de 1,1 % à 3 %, position moyenne sous 10.</i>",
      "<b>Ramener le LCP sous 2,5 s :</b> images compressées et chargées plus tard. <i>Indicateur : LCP mobile dans PageSpeed, composante « expérience sur la page » du Quality Score.</i>"
    ],
    ads: [
      "<b>Objectif SMART :</b> 60 ventes par mois en 3 mois, avec un CPA maximal d'environ 47 €.",
      "<b>Budget à rebours :</b> 60 ÷ 1,5 % = 4 000 clics ; 4 000 × 0,70 € = 2 800 € par mois, dont 10 à 15 % pour les tests.",
      "<b>Rentabilité :</b> CA = 60 × 120 = 7 200 € ; ROAS ≈ 2,6 ; marge = 2 880 € ; profit = 80 € ; ROI ≈ +3 %. C'est tout juste rentable : il faut améliorer la landing. À 2 % de conversion, le même objectif coûte 2 100 € et le ROI passe à +37 %.",
      "<b>Structure :</b> une campagne Search « Luminaires, France » avec des groupes serrés (suspension design, lampadaire design, applique murale). En complément, une campagne Shopping alimentée par le flux Merchant Center.",
      "<b>Mots-clés :</b> correspondance expression pour démarrer, exacte sur les meilleurs. Négatifs : -gratuit, -occasion, -bricolage, -emploi.",
      "<b>Annonces :</b> RSA reprenant le mot-clé du groupe, composants (liens annexes, accroches), landing = la page catégorie correspondante, pas l'accueil.",
      "<b>Enchères et tracking :</b> balise de conversion « achat » via Google Tag Manager, GA4 lié. Maximiser les clics au lancement, puis maximiser les conversions, puis ROAS cible.",
      "<b>KPIs :</b> CTR, CPC, taux de conversion, CPA, ROAS, lus en chaîne."
    ]
  },
  grid: [
    "J'ai relevé le problème d'indexation (380 sur 1 400) et proposé une cause",
    "J'ai comparé le LCP de 4,8 s au seuil de 2,5 s",
    "J'ai repéré les titles dupliqués et l'absence de meta description",
    "J'ai parlé du contenu dupliqué ou des données structurées",
    "Mes 3 recommandations sont priorisées et chacune a un indicateur de succès",
    "J'ai calculé les clics nécessaires (4 000) et le budget (2 800 €)",
    "J'ai calculé le ROAS ou le ROI et conclu sur la rentabilité",
    "J'ai proposé une structure campagne > groupes thématiques",
    "J'ai cité des correspondances et des mots-clés négatifs",
    "J'ai justifié la stratégie d'enchères et mentionné le tracking"
  ]
},
{
  id: 2, name: "Clinique vétérinaire des Arceaux", tag: "Commerce local · prise de rendez-vous",
  pitch: "Une clinique vétérinaire de quartier à Montpellier veut 30 nouveaux rendez-vous par mois. Son site existe depuis 6 ans mais n'attire presque que des clients qui la connaissent déjà.",
  data: [
    ["Google Business Profile", "Horaires absents, 3 photos, 12 avis (note 3,9), aucune réponse aux avis."],
    ["Coordonnées", "L'ancien numéro de téléphone figure encore sur 2 annuaires."],
    ["Site", "9 pages. Title de l'accueil : « Accueil ». Une seule page « Nos services » pour tout. Pas de page « urgences »."],
    ["PageSpeed (mobile)", "LCP 5,2 s · INP 150 ms · CLS 0,28."],
    ["Search Console", "70 % des impressions sur le nom de la clinique. Position 34 sur « vétérinaire montpellier »."],
    ["Business", "Première consultation : 65 € en moyenne, marge 60 %. Taux de conversion de la page de prise de rendez-vous : 8 %. CPC estimé : 1,20 €."]
  ],
  sol: {
    diag: [
      "<b>SEO local :</b> fiche Google Business Profile incomplète (pas d'horaires, 12 avis à 3,9, aucune réponse) et coordonnées incohérentes. La clinique est peu visible sur les recherches « près de chez moi ».",
      "<b>Visibilité :</b> 70 % des impressions sur le nom de la clinique (intention navigationnelle) et position 34 sur « vétérinaire montpellier ». Elle ne capte pas de nouveaux clients.",
      "<b>On-page :</b> title « Accueil » et une page fourre-tout. Aucune page ne répond à une intention précise, alors qu'un mot-clé = une intention = une page.",
      "<b>Technique :</b> LCP 5,2 s (seuil 2,5 s) et CLS 0,28 (seuil 0,1). L'INP est bon."
    ],
    recos: [
      "<b>Remettre la fiche locale à niveau :</b> catégories, horaires, photos, posts ; même nom, adresse et téléphone partout ; demander un avis après chaque consultation et répondre à tous. <i>Indicateur : de 12 à 50 avis, note supérieure à 4,5, appels et itinéraires depuis la fiche.</i>",
      "<b>Créer une page par service et par intention</b> (urgences vétérinaire Montpellier, vaccination, stérilisation) avec title, H1 et meta optimisés, à 3 clics maximum. <i>Indicateur : position sur « vétérinaire montpellier » de 34 au top 10, impressions hors marque.</i>",
      "<b>Corriger la vitesse mobile :</b> LCP sous 2,5 s, CLS sous 0,1 (réserver la place des images). <i>Indicateur : Core Web Vitals dans PageSpeed et la Search Console.</i>"
    ],
    ads: [
      "<b>Objectif SMART :</b> 30 prises de rendez-vous par mois via Google Ads, avec un CPA maximal de 15 €.",
      "<b>Budget à rebours :</b> 30 ÷ 8 % = 375 clics ; 375 × 1,20 € = 450 € par mois (15 € par jour).",
      "<b>Rentabilité :</b> CA = 30 × 65 = 1 950 € ; ROAS ≈ 4,3 ; marge = 1 170 € ; profit = 720 € ; ROI = +160 %, sans compter les visites suivantes du client.",
      "<b>Structure :</b> une campagne Search locale (Montpellier et 15 km autour, français) avec 3 groupes : vétérinaire montpellier, urgences vétérinaire, vaccination et stérilisation.",
      "<b>Mots-clés :</b> expression et exacte. Négatifs : -emploi, -formation, -école, -salaire, -gratuit, -stage.",
      "<b>Annonces :</b> RSA par groupe, composants appel et lieu (essentiels en local), landing = la page du service avec la prise de rendez-vous.",
      "<b>Enchères et tracking :</b> conversions = formulaire de rendez-vous et appels, via Google Tag Manager. CPC manuel au départ (petit budget), puis maximiser les conversions, puis CPA cible à 15 €.",
      "<b>KPIs :</b> CTR, CPC, taux de conversion, CPA ; côté SEO : positions, impressions hors marque, avis."
    ]
  },
  grid: [
    "J'ai diagnostiqué la fiche Google Business Profile et les avis",
    "J'ai relevé l'incohérence des coordonnées (nom, adresse, téléphone)",
    "J'ai analysé la dépendance aux recherches de marque et la position 34",
    "J'ai comparé LCP et CLS aux seuils (2,5 s et 0,1)",
    "Mes 3 recommandations sont priorisées et chacune a un indicateur de succès",
    "J'ai calculé les clics nécessaires (375) et le budget (450 €)",
    "J'ai calculé le CPA (15 €) et vérifié la rentabilité",
    "J'ai proposé un ciblage géographique et des groupes thématiques",
    "J'ai cité des mots-clés négatifs et des composants adaptés au local (appel, lieu)",
    "J'ai justifié la stratégie d'enchères et défini les conversions à suivre"
  ]
},
{
  id: 3, name: "Savonnerie du Larzac", tag: "E-commerce · France et lancement en Allemagne",
  pitch: "Une marque de cosmétiques naturels a migré son site il y a 2 mois et se lance en Allemagne. Le trafic naturel s'effondre. La direction veut 150 ventes par mois via Google Ads.",
  data: [
    ["Migration", "Les anciennes URL sont redirigées en 302. Trafic organique : −35 % depuis la migration."],
    ["Version allemande", "Dossier /de/ traduit automatiquement, mots-clés traduits mot à mot, aucune balise hreflang."],
    ["Blog", "800 articles générés par IA en 3 semaines, non relus, très proches les uns des autres."],
    ["Liens", "L'ancien prestataire a acheté 200 liens. Une « action manuelle » est signalée dans la Search Console."],
    ["PageSpeed (mobile)", "LCP 2,1 s · INP 320 ms · CLS 0,04."],
    ["Business", "Panier moyen 38 € · marge brute 55 % · taux de conversion 2,5 % · CPC estimé 0,35 €."]
  ],
  sol: {
    diag: [
      "<b>Migration :</b> redirections en 302 (temporaires) au lieu de 301. Les signaux ne sont pas transférés aux nouvelles URL, d'où la chute de 35 %.",
      "<b>International :</b> pas de hreflang et une traduction mot à mot. Google ne sait pas quelle version servir, et les mots-clés ne correspondent pas aux recherches allemandes (localiser ≠ traduire).",
      "<b>Contenu :</b> 800 articles IA produits en masse sans relecture. C'est du contenu à grande échelle sans valeur : il échoue au test people-first et expose à une sanction.",
      "<b>Popularité :</b> liens achetés = black hat. L'action manuelle fait peser un risque de désindexation.",
      "<b>Technique :</b> INP à 320 ms, au-dessus du seuil de 200 ms. LCP et CLS sont bons."
    ],
    recos: [
      "<b>Passer toutes les redirections en 301</b> et contrôler avec Screaming Frog. <i>Indicateur : trafic organique revenu au niveau d'avant migration, erreurs d'exploration dans la Search Console.</i>",
      "<b>Sortir du black hat :</b> faire retirer les liens achetés et demander un réexamen ; supprimer ou passer en noindex les articles sans valeur, réécrire les meilleurs avec une vraie expertise. <i>Indicateur : levée de l'action manuelle, clics organiques.</i>",
      "<b>Refaire l'Allemagne proprement :</b> balises hreflang, étude de mots-clés allemande, contenus localisés. <i>Indicateur : impressions et positions sur le marché allemand.</i>"
    ],
    ads: [
      "<b>Objectif SMART :</b> 150 ventes par mois, avec un CPA maximal de 14 € (la marge par vente est d'environ 21 €).",
      "<b>Budget à rebours :</b> 150 ÷ 2,5 % = 6 000 clics ; 6 000 × 0,35 € = 2 100 € par mois, dont 10 à 15 % pour tester l'Allemagne.",
      "<b>Rentabilité :</b> CA = 150 × 38 = 5 700 € ; ROAS ≈ 2,7 ; marge = 3 135 € ; profit = 1 035 € ; ROI ≈ +49 %.",
      "<b>Structure :</b> une campagne Shopping (flux Merchant Center), adaptée au e-commerce, et une campagne Search avec des groupes serrés : savon naturel, shampoing solide, coffret cadeau.",
      "<b>Mots-clés :</b> expression et exacte. Négatifs : -recette, -fabriquer, -diy, -gratuit, -emploi.",
      "<b>Annonces :</b> RSA par groupe, composants (liens annexes, accroches), landing = la catégorie correspondante.",
      "<b>Enchères et tracking :</b> balise « achat » avec la valeur de la commande via Google Tag Manager. Maximiser les conversions, puis ROAS cible.",
      "<b>KPIs :</b> ROAS, CPA, CTR, taux de conversion. Plan de test : un titre avec le prix contre un titre sans prix, une variable à la fois."
    ]
  },
  grid: [
    "J'ai expliqué la chute de trafic par les redirections 302 au lieu de 301",
    "J'ai relevé l'absence de hreflang et le problème de traduction mot à mot",
    "J'ai qualifié les 800 articles IA de contenu de masse à risque",
    "J'ai identifié les liens achetés comme black hat, avec le risque associé",
    "Mes 3 recommandations sont priorisées et chacune a un indicateur de succès",
    "J'ai calculé les clics nécessaires (6 000) et le budget (2 100 €)",
    "J'ai calculé le ROAS ou le ROI et conclu sur la rentabilité",
    "J'ai pensé à Shopping en plus du Search pour ce e-commerce",
    "J'ai cité des correspondances et des mots-clés négatifs",
    "J'ai justifié la stratégie d'enchères et le suivi de la valeur des ventes"
  ]
}
],

/* Les 12 blocs du support d'oral */
sure: [
  ["C'est quoi la structure d'une campagne Google Ads ?",
   "<p>Un compte Google Ads est organisé en <b>4 niveaux emboîtés</b> :</p><ol><li><b>Compte</b> : identité, facturation, accès utilisateurs.</li><li><b>Campagne</b> : réseau, objectif, budget quotidien, stratégie d'enchères, zones géographiques, langues.</li><li><b>Groupe d'annonces</b> : un thème serré de mots-clés.</li><li><b>Annonces et mots-clés</b> : l'annonce répond exactement aux mots-clés de son groupe.</li></ol><p><b>Exemple :</b> campagne « Search, Isolation, Hérault » ; groupe « isolation combles » (isolation combles prix, devis isolation combles) ; groupe « isolation murs » (isolation murs intérieur, isolation par l'extérieur prix).</p><p><b>Pourquoi c'est important :</b> une structure lisible donne des enchères pilotables et un Quality Score qui monte. Le désordre se paie en euros.</p><p class=\"mn\">Moyen mnémotechnique : « C-C-G-A », Compte, Campagne, Groupe, Annonces.</p>", 5],
  ["Comment calculer le CTR ?",
   "<p><b>CTR = clics ÷ impressions × 100.</b> C'est le taux de clic (Click-Through Rate), exprimé en pourcentage.</p><p><b>Exemple :</b> 50 clics pour 1 000 impressions, soit 50 ÷ 1 000 = 0,05, donc un CTR de 5 %.</p><p><b>Ce qu'il diagnostique :</b> l'attractivité de l'annonce (ou du résultat en SEO). Un CTR faible veut dire que l'annonce ne donne pas envie de cliquer : on retravaille les titres, les descriptions et les composants.</p>", 6],
  ["Pourquoi est-il indispensable d'avoir le tracking sur Google Ads ?",
   "<p>Parce que <b>sans conversion mesurée, il n'y a pas de pilotage, pas d'enchères intelligentes et pas de ROI démontrable</b>.</p><ul><li><b>Pilotage :</b> impossible de savoir quels mots-clés et quelles annonces rapportent des ventes ou des leads, donc de calculer le CPA et le ROAS.</li><li><b>Enchères intelligentes :</b> maximiser les conversions, CPA cible et ROAS cible ont besoin des conversions pour fonctionner. L'algorithme apprend de ce que tu mesures.</li><li><b>ROI :</b> sans chiffre d'affaires relié aux clics, on ne peut pas justifier le budget.</li></ul><p><b>Les 4 briques à citer :</b> balise de conversion via Google Tag Manager ; GA4 lié à Google Ads ; auto-tagging (GCLID) et UTM sur les autres liens ; contrôle avec Tag Assistant (chaque conversion se déclenche une fois, au bon moment).</p>", 6],
  ["La meta description fait-elle monter dans le classement ?",
   "<p><b>Non.</b> La meta description n'est <b>pas un critère de classement</b>.</p><p>En revanche, elle joue sur le <b>CTR</b> : c'est le texte affiché sous le titre dans les résultats, donc l'argument de clic. Une bonne meta description apporte plus de visiteurs à position égale.</p><p><b>La règle :</b> environ 150 à 160 caractères, unique pour chaque page, avec le bénéfice et une incitation à cliquer.</p><p class=\"mn\">À ne pas confondre avec la balise title, qui, elle, compte pour le classement (55 à 60 caractères, mot-clé en tête).</p>", 3],
  ["C'est quoi le Quality Score ?",
   "<p>Le Quality Score (niveau de qualité) est la <b>note de 1 à 10 que Google attribue à chaque mot-clé</b> dans Google Ads.</p><p><b>Ses 3 composantes :</b></p><ol><li><b>Taux de clic attendu</b> : l'annonce donne-t-elle envie de cliquer ?</li><li><b>Pertinence de l'annonce</b> : répond-elle exactement à la requête ?</li><li><b>Expérience sur la page de destination</b> : la landing est-elle utile, rapide, adaptée au mobile ?</li></ol><p><b>À quoi il sert :</b> il entre dans l'Ad Rank, qui décide de la position de l'annonce. Plus la qualité est haute, plus le CPC réellement payé baisse : une annonce plus pertinente peut passer devant une enchère plus élevée.</p><p class=\"mn\">La chaîne à retenir : landing optimisée → Quality Score en hausse → CPC en baisse.</p>", 5]
],
blocs: [
  ["Contexte et objectif", "L'entreprise, son marché, l'objectif marketing visé, chiffré."],
  ["Mots-clés", "20 à 30 requêtes : volume, intention, difficulté, page cible."],
  ["Audit technique", "Indexation, Core Web Vitals, erreurs de crawl, mobile."],
  ["On-page et contenu", "5 pages clés : title, Hn, contenu, maillage, E-E-A-T."],
  ["Concurrents", "Qui occupe la SERP, avec quels contenus et quelles forces ?"],
  ["Plan d'actions", "Quick wins et chantiers de fond, priorisés par impact et effort."],
  ["Objectif et budget", "Objectif SMART, budget à rebours, CPA cible."],
  ["Structure", "Campagne(s), groupes, mots-clés, correspondances, négatifs."],
  ["Annonces et landing", "RSA complètes, composants, page de destination justifiée."],
  ["Enchères et tracking", "Stratégie d'enchères argumentée, conversions suivies."],
  ["Tableau de bord", "Maquette en 3 étages SEO + SEA, sources de données."],
  ["Plan de test", "3 tests prévus, calendrier de lecture, seuils de décision."]
]
};

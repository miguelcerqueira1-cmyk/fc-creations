# CLAUDE.md — FC Créations

Boutique en ligne des créations au crochet de **Fabienne Cerqueira** (« FC Créations — Artisanat
créatif & tissage ») : peluches, décorations de Noël, attrape-rêves, vêtements.

## Règle de reprise (obligatoire)
- **Lire `STATE.md` en premier** à chaque nouvelle session et après chaque `/clear` : il contient
  l'état d'avancement, les décisions prises, les prix, les tâches en cours.
- **Mettre `STATE.md` à jour à chaque avancée** (nouvelle création, prix, décision, démarche
  administrative), dans le même commit que la modification.
- Ce fichier-ci ne contient que les règles stables : ne pas y écrire d'historique.

## Stack et structure
- Site statique, **page unique** `index.html` (HTML + CSS + JS vanilla dans le même fichier, aucun
  bundler, aucune dépendance npm). Polices Google Fonts : Young Serif (titres), Karla (texte),
  Caveat (manuscrit), Cinzel + Cormorant Garamond (logo).
- `img/` : photos des créations (JPEG 900 × 900, qualité 80, progressif), référencées par
  `photos:[...]` dans `PRODUCTS`.
- `outils/` : chaîne photo (Python) — `detourer.py` (rembg, modèle birefnet-general) et
  `studio_blanc.py` (fond blanc, ombre, format carré). Voir l'en-tête de chaque script.
- `.nojekyll` : GitHub Pages sert les fichiers tels quels.
- Publication : **GitHub Pages**, branche `main`, racine →
  https://miguelcerqueira1-cmyk.github.io/fc-creations/ (provisoire : GitHub Pages n'est pas fait
  pour une boutique commerciale ; hébergement à changer au lancement, voir STATE.md).

## Organisation du code (`index.html`)
- Données : `PRODUCTS` (id, cat, name, sub, mode stock/order/custom, stock, price, draft = prix
  provisoire, weight g, dims carton cm, size, care, photos, desc, fair {mat €, h heures} interne),
  `CATS`, `MATIERES` (par catégorie), `RATES` (Mondial Relay / Colissimo, au poids), `SIZES`,
  `HOOPS` / `FEATHERS` / `RIBBONS` (attrape-rêves personnalisé), `REVIEWS` / `HOMES` / `FEED`
  (exemples, affichés seulement si `EXEMPLES=true`), `FAQ`, `VETEMENTS_ARCHIVE` (non affichés), `FEATURED` (8 créations de l'accueil), `NAV`.
- Vues : `V.home`, `V.shop`, `V.product`, `V.custom` (formulaire sur-mesure), `V.reviews`, `V.faq` ;
  routeur `go(view,id,cat,mode)` qui écrit l'adresse (`#creation/<id>`, `#boutique/<cat>`,
  `#sur-mesure`, `#questions`, `#avis`) ; `routeFromHash()` la relit (lien direct, bouton retour) ; actions par `data-act` / `data-go` / `data-bind` ; panier en
  `localStorage` (`fc-cart`) dans un tiroir latéral.
- Champs utiles : `sold:true` (vendue, refaisable), `eyes:"crochet"` (yeux crochetés).
- En-tête : balises `og:` (aperçu de partage) avec l'adresse absolue du site, à mettre à jour si
  l'adresse change.
- Ajouter une création : une entrée dans `PRODUCTS` (avant `nuit-marine` pour les peluches) +
  photos dans `img/` traitées avec `outils/` ; vérifier sur téléphone (390 px) et ordinateur.

## Charte graphique
- Couleurs : terracotta `#A84C38` (actions, prix), terracotta foncé `#7A2E1E`, lin `#F5EFE6`
  (fond), sauge `#8A9A86` (infos calmes). Variables CSS sur `:root`, mode sombre prévu.
- Logo : médaillon redessiné (cercle, feuillage, crochet + aiguille, monogramme FC, petit
  attrape-rêves) + texte en arc « FC CRÉATIONS » ; fonctions `logoParts` / `logoMark` / `logoFull`.
- **Photos produits : fond blanc uni**, format carré, création centrée, ombre douce.
  Exceptions validées : 2 attrape-rêves gardés sur leur mur coloré (bleu et terracotta).
- Ton : français, chaleureux, simple ; « Fait main en France », lien direct avec la créatrice.
  Le site parle **à la première personne** (« je » = Fabienne) ; le prénom reste aux endroits clés
  (sous le logo, présentation, signature de la carte cadeau, « — Fabienne » de l'encart couleurs).

## Règles permanentes
- **Téléphone d'abord** : aucun défilement horizontal (tester à 390 px).
- **Jamais de personnage protégé** (Disney, Pokémon, Marvel, Tom et Jerry, Marsupilami, Babar,
  Schtroumpfs, Pinocchio Disney…) ni de photo de livre de patrons sur le site.
- Ne jamais inventer d'information : prix, tailles, matières, certifications viennent de
  l'utilisateur ou de ses étiquettes. Ce qui manque est affiché comme manquant ou provisoire.
- Mentions obligatoires : prix final « TVA non applicable, art. 293 B du CGI », frais de port
  visibles avant la commande, composition des textiles.
- Ne pas publier de données personnelles (n° de sécurité sociale, téléphone, adresse) dans le
  dépôt ; l'adresse n'apparaîtra que dans les pages légales, au lancement.
- L'utilisateur n'est pas développeur et utilise surtout son téléphone : expliquer simplement,
  en français.
- Commits en français, terminés par les lignes d'attribution demandées par la session ; aucun nom
  de modèle d'IA dans le dépôt.

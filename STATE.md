# STATE.md — état d'avancement FC Créations (mis à jour le 30/11/2026)

À lire en premier à chaque reprise. À mettre à jour à chaque avancée.

## 1. Objectif
Ouvrir la boutique en ligne **en janvier 2027** (donc pas de date limite de Noël sur le site). Livraison **France métropolitaine uniquement** pour l'instant. Activité passion de Fabienne (elle est salariée à
côté) : prix accessibles qui rentabilisent ses créations, sans viser un salaire pour l'instant.

## 2. Ce qui est en ligne (site maquette)
- Lien public : https://miguelcerqueira1-cmyk.github.io/fc-creations/
- (Ancienne adresse `…/-coach-echecs/fc-creations/` = redirection vers celle-ci.)
- Copie privée sur claude.ai (artifact de l'ancien compte, non modifiable depuis un autre compte).

### Pages et fonctions codées et validées
- **Accueil** : héro (2 vraies photos : attrape-rêves Mandala doré + Dragon des Neiges, cliquables ;
  peluches et attrape-rêves comptent autant), bandeau de réassurance (fait main en France, matières, emballage, lien
  créatrice), 8 créations vedettes + « Voir les N créations », 3 modes de commande (stock / sur
  modèle / sur-mesure), aperçu du configurateur, présentation de Fabienne (photo du logo sur
  toile), avis et galerie « Chez vous » (EXEMPLES, signalés comme tels), fil Instagram/TikTok
  (exemples), encart « Envie d'un autre doudou ? » (modèles sur commande → formulaire).
- **Boutique** : filtres par catégorie (Peluches & doudous, Noël, Attrape-rêves) et par mode
  d'achat.
- **Adresse par page** (30/11/2026) : `#creation/dragon`, `#boutique/noel`, `#sur-mesure`,
  `#questions`, `#avis` → liens partageables, bouton retour du téléphone fonctionnel, titre
  d'onglet par création.
- **Aperçu de partage** (WhatsApp, Facebook…) : `img/apercu-partage.jpg` (logo + mandala + dragon +
  lutin) ; icônes `img/favicon-32.png`, `img/icone-180.png` ; langue fr + description Google.
  ⚠️ L'adresse du site est écrite dans les balises `og:` : à changer avec le nom de domaine.
- **FAQ** (`#questions`, menu « Questions » + pied de page) : 9 questions, réponses tirées des
  infos validées (couleurs, autres modèles, âge/yeux, délais, livraison, cadeau, matières,
  entretien, retours).
- **Réglage `EXEMPLES`** (dans `index.html`) : **`false` depuis le 30/11/2026** (demande de
  l'utilisateur) → avis, galerie « Chez vous », fil Instagram/TikTok d'exemple et menu « Avis »
  masqués. Les remettre (`true`) seulement avec de vrais avis. Vrais avis prévus : proches ayant déjà acheté
  (avis Google aussi).
- **Ton « je »** (02/12/2026) : tout le site parle à la première personne (Fabienne), prénom gardé
  aux endroits clés.
- **Couleurs modifiables** (peluches, attrape-rêves et Noël) : encart sur chaque fiche « Toutes les
  couleurs sont modifiables » + bouton « Demander d'autres couleurs » (formulaire pré-rempli).
- **Statut « vendue »** : mettre `sold:true` sur une création → pastille « Vendue · refaisable sur
  commande », plus d'ajout au panier, bouton « Demander à la refaire » (formulaire pré-rempli).
  Pour l'instant rien n'est vendu. Les pièces uniques affichent « si elle trouve preneur, Fabienne
  peut la refaire sur commande ».
- **Fiche produit** : galerie de photos (miniatures), badge stock, prix, phrase « crochetée à la
  main… », emballage cadeau + mot manuscrit (+ 3,90 €, aperçu de la carte), quantité, frais de
  port (Mondial Relay / Colissimo au poids) et date de livraison estimée, onglets Détails
  (dimensions, **matières**, poids, carton) / Carnet de soins / Livraison, avis, « Vous aimerez
  aussi ».
- **Attrape-rêves personnalisé** : taille 15 / 22 / 30 cm (29 / 35 / 45 €), cercle **blanc ou
  noir uniquement**, 7 couleurs de plumes, jusqu'à 3 rubans parmi 7, perles bois + 2 €, résumé
  dynamique, aperçu dessiné.
- **Projet sur-mesure** : formulaire (type, occasion, date, budget, description, photo
  d'inspiration, coordonnées) — **n'envoie rien pour l'instant**.
- **Avis** : liste + galerie + formulaire (non enregistré).
- **Panier** : tiroir, quantités, emballage cadeau, transporteur, total ; « Passer commande »
  = fenêtre d'explication (aucun paiement branché).
- Pied de page : newsletter (non enregistrée), liens, réassurance, mentions légales en liste à
  compléter.
- Retirés à la demande : page/onglet « Prix juste » (détail matières/temps), dessins d'exemple,
  pantin (Pinocchio), peluche tachetée (Marsupilami), petit chat gris (sera refait),
  **tous les vêtements** (30/11/2026 : rangés dans `VETEMENTS_ARCHIVE` dans `index.html`, avec
  photos et textes ; l'utilisateur dira lesquels remettre), « Sac ou pochette » du formulaire.

### Catalogue (33 créations + attrape-rêves personnalisé) — prix validés
| Catégorie | Créations et prix |
|---|---|
| Noël | Lutin 40 cm 39 € · Lutine 38 cm 39 € · Casse-noisette Soldat rouge 54 cm 59 € · Casse-noisette Boutons d'or 70 cm 79 € · Gnome des neiges 60 cm 59 € · Gnome des bois 60 cm 59 € |
| Peluches | Baleines jaune / rose 7 cm 12 € · Chien, Tortue des mers, Pieuvre, Grenouille (10–15 cm) 22 € · Petit Bouc 29 € · Tortue Exploratrice 35 € · Lapin, Loup, Monstre, Épouvantail, Hippopotames ×2, Lion, Vache, Éléphant, Loutre 39 € · Gorille 30 cm, Petit Voyageur 40 cm 45 € · Dragon des Neiges 50 cm 59 € (02/12/2026, était 49 €) · Abeille 50 cm 59 € |
| Attrape-rêves | Nuit marine, Mandala doré, Mandala Lune blanche, Sous-bois (Ø 50 cm) 65 € · triple Ciel d'été (20/15/10 cm) 49 € · personnalisé 29–45 € |
| Vêtements | **retirés du site** (archivés : ensemble à franges, poncho, 2 pulls, 5 gilets, débardeur ; anciens prix provisoires 39–75 €) |

Grille de prix validée (peluches, temps « devant la télé ») : mini 12 € · petites 22 € ·
moyennes 4–5 h 39 € · grandes ~10 h 59 € · exception 79 €. Matières très peu chères (laine
1,99 € / 100 g, yeux quelques centimes).

## 3. Choix validés
- Identité : logo officiel redessiné, palette terracotta / lin / sauge, photos **fond blanc**.
- Matières affichées : peluches et Noël « Fil 100 % acrylique, rembourrage 100 % polyester » +
  « Fil certifié OEKO-TEX® Standard 100 » (laine Zeeman, toutes les pelotes identiques) ;
  vêtements « 100 % acrylique » ; attrape-rêves « Fil de coton, cercle, plumes, rubans, perles ».
- Yeux des peluches : **crochetés** pour l'abeille, l'épouvantail, le dragon, la grenouille et la
  pieuvre (champ `eyes:"crochet"`) ; les autres peluches = yeux de sécurité → carnet de soins
  « Ne convient pas aux enfants de moins de 36 mois » (mention prudente, à revoir avec l'EN 71).
  01/12/2026 : l'utilisateur confirme que **les yeux de sécurité utilisés sont aux normes** (vérifié).
  Descriptions « doudou » gardées telles quelles (décision de l'utilisateur).
  Mention « moins de 36 mois » **gardée par prudence** (décision de l'utilisateur).
- Présentation de Fabienne : crochet = sa passion depuis plusieurs années, **a appris seule**, très
  minutieuse (chaque détail), réalise énormément de choses, aussi sur commande. Pas encore de vidéos Instagram / TikTok (projet).
- Frais de port : tarifs publics 2026 au poids (Mondial Relay 4,15 € ≤ 500 g, 5,99 € ≤ 1 kg ;
  Colissimo 7,59 € / 9,59 €), emballage compté 100 g, pas de supplément de volume.
- Paiement envisagé : **site actuel + liens de paiement Stripe** (0 € / mois) ; Shopify possible
  plus tard. Décision finale à prendre.
- Peluches déjà faites (ouate d'oreiller) : à terme **fournitures 100 % EN 71** ; idée validée :
  les garder comme modèles d'exposition et refaire sur commande.
- Modèles des livres de patrons : pas de photos du livre ; « catalogue complet sur demande »
  via l'encart et le formulaire.

## 3 bis. Communication
- Kit réseaux (artifact privé claude.ai) : 33 épingles Pinterest, 6 premières publications
  Instagram/Facebook, message pour les groupes locaux (Lille). Pas de tableau « naissance ».
- `communication/pinterest-epingles.csv` : import en masse des 33 épingles (compte pro Pinterest,
  sur ordinateur : Paramètres → Créer des épingles en masse). Photos lues sur le site public :
  à régénérer si l'adresse du site change.
- Plan : fiche Google (à la réception du SIRET), Instagram, Page Facebook (pas le compte perso),
  Pinterest, groupes Facebook locaux ; ~1 h / semaine ; pub payante seulement quand le paiement
  marche (3–5 €/jour, Lille + 30 km). Vidéos : mains seulement, à confirmer avec Fabienne.

## 4. Administratif
- Micro-entreprise **déposée le 09/11/2026** au guichet unique INPI : entrepreneur individuel,
  activité artisanale non réglementée (fabrication textile au crochet), nom commercial
  « FC créations », domicile, déclaration trimestrielle, micro-BIC, franchise de TVA, versement
  libératoire OUI, diffusion INSEE non. **SIRET en attente** (numéro de dossier conservé par
  l'utilisateur).
  **02/12/2026 : e-mail du guichet unique « 1 formalité en attente de régularisation »** → le dossier
  est bloqué tant que la correction demandée n'est pas faite (motif à lire sur l'espace
  e-procédures de l'INPI).
  Motifs du greffe (01/12/2026, « données déclaratives invalides ») : 1) adresses de la synthèse à
  aligner exactement sur le justificatif de local ; 2) dans l'activité principale, séparer la partie
  artisanale (fabrication) de la partie commerciale (vente) ; 3) supprimer la 2e activité (doublon).
  Attention : un 2e envoi mal corrigé = formalité invalidée.
  17/12/2026 : à la correction, erreur « nous n'identifions plus le valideur Greffes » → la
  correction a probablement retiré toute la partie commerciale (vente) : la vente doit rester
  déclarée (nature commerciale) dans l'activité principale pour que le greffe reste dans le dossier.
  18/12/2026 : l'utilisateur **refait un nouveau dossier complet** sur le guichet unique, guidé
  écran par écran (identité, adresses identiques au justificatif, une seule activité principale
  artisanale + vente commerciale). Ne garder qu'un seul dossier actif.
  Choix du nouveau dossier : activité principale unique (catégorie « Industrie et artisanat de
  fabrication » → « textile, cuir, habillement »), début 01/01/2027, nom de domaine laissé vide
  (à ajouter par modification une fois acheté), **versement libératoire NON** (foyer peu ou pas
  imposable ; option possible plus tard), activité salariée simultanée (agent mairie) → prévoir la
  demande de cumul d'activité accessoire auprès de l'employeur avant les premières ventes.
  **18/12/2026 : nouveau dossier envoyé** sans message d'erreur (Sirène non diffusible, pas de
  prospection, correspondance = entrepreneur). En attente du greffe / du SIRET. L'ancien dossier
  n'a pas pu être supprimé (annulation demandée dans les observations).
- Banque : BoursoBank perso pour les achats de démarrage ; **Bourso Business** à ouvrir avec le
  SIREN (le compte perso ne doit pas recevoir les ventes).
- Mail à envoyer à Rascol pour certificats EN 71 (yeux 8 mm, fibre Hoooked, Catona) — en
  attente. Sources EN 71 repérées : Atelier de la Création (yeux EN71-1/2/3), Mercerie Durand
  (ouate EN 71), Gründl / Catona / Yarn and Colors (fils EN71-3).

## 5. Prochaines étapes (par priorité)
1. ~~Tailles exactes~~ : reçues le 02/12/2026 (bouc ~21, loutre ~25, vache 25, tortue exploratrice 20,
   éléphant 30, gorille 30, lion ~30, petit voyageur 40, dragon 50 cm) et ajoutées au site.
2. **Vêtements** : dire lesquels remettre (depuis `VETEMENTS_ARCHIVE`) et leur prix.
   En attente aussi : perles « bois d'olivier », réponse « sous 48 h » et acompte de 30 % du
   formulaire sur-mesure (à confirmer) ; bouton « Voir les modèles » (fait à la commande) qui
   mène à une page vide tant qu'aucun modèle n'est dans ce mode ; texte du panier « Paiement
   sécurisé par carte » et fenêtre de commande à revoir quand le paiement sera choisi.
3. Liens **Instagram et TikTok** + e-mail de contact (site, cartes, autocollants).
4. Choisir **Stripe ou Shopify** ; réserver le **nom de domaine** (fc-creations.fr).
5. À réception du SIRET : Bourso Business, URSSAF, assurance RC Pro, **médiateur de la
   consommation**, puis rédiger **mentions légales, CGV, confidentialité**.
6. Brancher le paiement, le formulaire sur-mesure et la newsletter (service d'envoi à choisir) ;
   ajouter les vrais avis (proches, avis Google) dans `REVIEWS`, puis repasser `EXEMPLES` à `true`.
7. Migrer vers un hébergement compatible avec la vente (Netlify / Cloudflare Pages) + domaine
   (le nom du site pourra changer à la création de l'entreprise) ; mettre à jour `og:url` et
   `og:image` dans l'en-tête de `index.html`, et régénérer l'image d'aperçu si le nom change.
8. Peluches : fournitures EN 71, dossier technique, déclaration UE, étiquettes CE ; vêtements :
   étiquettes de composition.
9. Remettre le petit chat gris quand il sera refait.

## 6. Points à corriger / à surveiller
- Formulaires (sur-mesure, avis, newsletter) : affichage seulement, rien n'est envoyé.
- Liens Instagram / TikTok génériques (instagram.com, tiktok.com).
- Avis, galerie « Chez vous » et fil social d'exemple : masqués (`EXEMPLES=false`).
- Gilet kaki (fil jaune) et débardeur (traces grises) : défauts visibles sur les photos (si remis).
- Poids des colis estimés : à peser pour de vrai.
- Fichiers d'impression (autocollants Ø 5 cm, carte merci A6 recto/verso, carte de soins A6)
  générés dans une ancienne session et non gardés dans le dépôt : à régénérer (code dans
  `logoFull()` + charte) quand les @ Instagram/TikTok et l'e-mail seront connus.

## 7. Budget de lancement estimé (avec Stripe)
Nom de domaine ~10 €/an · médiateur 50–150 € · RC Pro 100–300 €/an · étiquettes 20–40 € ·
emballages 20–40 € · autocollants + cartes 30–55 € · fournitures EN 71 25–55 € (+ laine).
Total ≈ 300 à 650 € la 1re année. Shopify : + 30–40 €/mois.

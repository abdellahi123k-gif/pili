# Audit UX de la v3 (livre de règles UX de l'équipe)

Statuts : **OK** (déjà respecté), **corrigé** (corrigé en v3), **exception justifiée** (écart voulu, expliqué), **à faire** (pas encore vérifiable ou pas encore fait).
Seules les règles qui s'appliquent à ce site sont listées : il n'a ni formulaire (FRM), ni boutique (ECO), ni recherche, ni vidéo.
Les mesures viennent de `tools/captures.py` (Chromium, 1280×800 et 390×844).

## 1. Heuristiques (HEU)

| ID | Statut | Ce qui est fait |
|---|---|---|
| HEU-01 Visibilité de l'état | corrigé | Nouveau repère en haut à droite : « Salle 3 sur 5 · objet 2 sur 5 ». La mini-frise 2006 → 2046 et l'année restent en bas. Le décor glisse dès le premier cran, même sur un palier, donc chaque geste a une réponse visible. |
| HEU-02 Correspondance avec le monde réel | corrigé | Chaque époque montre ses cartels dans le média de son temps (journal, télévision, navigateur, notification, lunettes). Le visiteur avance « le long d'un mur » : le défilement fait marcher vers la gauche. |
| HEU-03 Contrôle et liberté | OK | Remonter défait tout, à tout moment (mécaniques = fonctions pures de la position). Début / Fin, et « Revenir à l'entrée » à la sortie. Le glissement de l'arrêt doux s'interrompt au moindre geste. |
| HEU-04 Cohérence | OK | Mêmes zones dans tous les cartels (étiquette, date, titre, image, texte, « Au musée parce que »), seul le cadre change. Les étiquettes Archive / Souvenir du futur gardent la même forme dans tous les médias. |
| HEU-05 Prévention des erreurs | OK | Rien ne peut être cassé : pas d'action, pas de saisie. L'arrêt doux évite de rester bloqué entre deux objets. |
| HEU-06 Reconnaître plutôt que se souvenir | OK | Chaque cartel est complet par lui-même ; la salle et la date sont toujours visibles. |
| HEU-07 Souplesse | OK | Clavier (flèches, espace, Début / Fin, P), commandes cachées pour sauter de salle en salle. |
| HEU-08 Esthétique et minimalisme | corrigé | Salle 3 : le bas de l'écran était encombré (grands chiffres, frise, pastille, mini-frise). Les grands chiffres passent en haut à droite derrière la grille ; seule la frise reste au-dessus de la mini-frise. |
| HEU-09 Messages d'erreur | OK | Un seul message : « Votre navigateur n'affiche pas la 3D : le musée reste visitable… ». Il dit ce qui se passe et rassure. |
| HEU-10 Aide | OK | Une seule consigne, « Faites défiler pour entrer » ; l'aide clavier est dans les commandes au focus. |

## 2. Lois de l'UX (LAW)

| ID | Statut | Ce qui est fait |
|---|---|---|
| LAW-03 Découpage | OK | Le texte long est découpé : étiquette, date, titre, image, paragraphe, « Au musée parce que ». |
| LAW-05 Charge cognitive | corrigé | Un seul cartel à la fois, immobile pendant la lecture (les cartels ne glissent qu'entre deux objets). Flash de collision adouci. |
| LAW-06 Seuil de Doherty | OK | Réponse au défilement à l'image suivante (moins de 20 ms). |
| LAW-08 Flow | corrigé | Le défilement libre de la v2 laissait chaque cartel lisible environ 1 s ; les paliers longs et l'arrêt doux donnent le temps de lire sans couper l'élan. |
| LAW-09 Objectif en vue | OK | Mini-frise qui se remplit de 2006 à 2046, « objet n sur N ». |
| LAW-12 Région commune | OK | Tout ce qui concerne un objet est dans un seul cadre (le cartel). |
| LAW-13 Proximité | OK | Le crédit est collé à son image ; la date est collée à l'étiquette. |
| LAW-15 Similarité | OK | Archive = tampon plein ; Souvenir du futur = pastille en pointillés et étoile ; Vous êtes ici = pastille ambre. Même forme dans tous les médias. |
| LAW-16 Connexion | OK | Frises reliées (entrée, salle 3, mini-frise). |
| LAW-20 Utilisateur actif | OK | Rien à lire avant de commencer : on fait défiler. |
| LAW-23 Pic et fin | OK | Pic : « Vous êtes ici », l'anneau qui se brise et la notification. Fin : la sortie claire et « Il vous reste à le construire ». |
| LAW-25 Attention sélective | OK | Les médias imitent des formes connues (journal, télé) mais restent dans la palette de la salle, sans rien qui ressemble à une publicité. |
| LAW-28 Von Restorff | OK | Un seul objet mis en avant à la fois (au centre, éclairé, en fleur), signalé par la forme et la taille, pas seulement la couleur. |
| LAW-30 Zeigarnik | OK | « objet 2 sur 5 » montre ce qui reste. |

## 3. Mise en page (LAY)

| ID | Statut | Ce qui est fait |
|---|---|---|
| LAY-01 Lecture en balayage | OK | Titre du cartel en gras et grand ; « Au musée parce que » en gras. |
| LAY-02 Mots importants en tête | OK | Titres repris du contenu (« Pluton devient planète naine. »). |
| LAY-03 Titres descriptifs | OK | h2 par salle, h3 par objet. |
| LAY-04 Une hiérarchie par écran | corrigé | Salle 3 désencombrée ; salle 2 : le titre de la salle passe dans la bande du haut, la bande du bas ne garde que la mini-frise. Salle 4 : le cartel ne passe plus sous le titre de la salle. |
| LAY-05 Grouper par l'espace | OK | |
| LAY-06 Grille et échelle d'espacement | OK | Espacements sur une échelle 4 / 8 / 12 / 16 / 24 / 40 / 64 px (`--s1` à `--s7`). |
| LAY-07 Texte aligné à gauche | OK | Tous les paragraphes de cartel sont alignés à gauche, aucun n'est justifié. |
| LAY-08 Contenu clé à gauche / en haut | OK | Sur la plupart des salles le cartel est à gauche ou en haut ; en salle 1 il est en haut à droite parce que la roue occupe la gauche. |
| LAY-10 Raison de faire défiler | OK | « Faites défiler pour entrer » et la frise coupée à droite. |
| LAY-11 Images porteuses de sens | corrigé | Nouveau : une image par objet, qui montre l'objet (Pluton, le détecteur, l'image du trou noir…). |
| LAY-12 Zones sûres | OK | `viewport-fit=cover`, marges `--pad` ; à vérifier sur un vrai téléphone à encoche. |

## 4. Typographie (TYP)

| ID | Statut | Ce qui est fait |
|---|---|---|
| TYP-01 Taille du texte courant | corrigé | Texte des cartels passé de 15 px (desktop) et 14 px (mobile) à **16 px** partout. Exception justifiée pour les petites mentions secondaires (crédit photo 11–12 px, mention « reconstitution », horloge, adresse) : ce sont des indications, pas du texte à lire, et les crédits complets sont aussi dans `CREDITS.md`. |
| TYP-02 Longueur de ligne | corrigé | Cartels élargis (journal 620 px, télé 560 px, navigateur 660 px) : 45 à 80 caractères par ligne sur desktop. Le journal a une colonne plus étroite (environ 40 caractères), comme un vrai journal. |
| TYP-03 Interlignage | OK | 1,42 à 1,55 pour le texte, 1,04 à 1,2 pour les titres. |
| TYP-04 Agrandissement 200 % | à faire | Les cartels ont une hauteur libre (pas de hauteur fixe), mais à 200 % un cartel long dépasse l'écran : il faudrait une variante qui défile ou un texte court. Non traité dans cette version. |
| TYP-05 Échelle typographique | OK | Environ 8 tailles (11, 12, 13, 16, 19–22, 24–31, 34–54, très grand décor). |
| TYP-06 Peu de polices | exception justifiée | Lexend partout, plus une police serif système (Georgia / Times) **uniquement** pour la coupure de journal de la salle 1 : c'est ce qui fait lire « journal ». Aucune police de vrai journal n'est imitée. |
| TYP-07 Pas de texte justifié | OK | |
| TYP-08 Peu de capitales | exception justifiée | Capitales seulement pour de très courtes étiquettes (« Archive », la date, « Flash spécial », l'en-tête des lunettes), jamais pour une phrase. |
| TYP-09 Titres structurés | OK | Un h1 (entrée), h2 par salle et pour la sortie, h3 par objet ; le titre visuel du journal (« La Gazette du Musée ») n'est pas un titre HTML. |
| TYP-10 Vrai texte | OK | Tout le texte est du HTML. Les seuls mots dans des images sont décoratifs (« Bonjour », « CO₂ » dans les illustrations, le texte du schéma Bitcoin) et repris par le texte alternatif. |
| TYP-11 Chiffres tabulaires | corrigé | Horloge de la télé et repère « objet n sur N » en chiffres tabulaires. |
| TYP-12 Contraste et graisse | OK | Pas de graisse fine pour le texte courant (400 minimum). |

## 5. Couleur et contraste (COL)

| ID | Statut | Ce qui est fait |
|---|---|---|
| COL-01 Contraste du texte | corrigé | Contraste **mesuré sur les pixels réels** sous chaque ligne de texte, pour chaque cartel, desktop et mobile (tableau en fin de document). Tout passe 4,5:1 (3:1 pour les grands titres), sauf les souvenirs 2043 et 2046 (voir l'exception plus bas). Les lunettes RA ont une plaque à 80 % d'opacité pour tenir le contraste même devant la lueur verte. |
| COL-02 Contraste des éléments non textuels | OK | Contour de focus 3 px ; bords des cartels et des tuiles au-dessus de 3:1. |
| COL-03 Jamais la couleur seule | OK | Archive / Souvenir du futur / Vous êtes ici diffèrent par la forme (tampon plein, pointillés et étoile, point qui pulse) et le texte, pas seulement la couleur. |
| COL-05 Couleur par rôle | OK | Une couleur d'accent par salle, utilisée pour la date et « Au musée parce que ». |
| COL-07 Couleurs conventionnelles | corrigé | Le bandeau « Flash spécial » est argent et noir, pas rouge : il ne signale pas une erreur et reste dans la palette de la salle. |
| COL-09 Texte sur image | OK | Aucun texte posé directement sur une photo : le titre de la télé est sur une plaque pleine, l'horloge, le logo et le crédit ont chacun leur fond. |

## 6. Navigation (NAV)

| ID | Statut | Ce qui est fait |
|---|---|---|
| NAV-01 Navigation visible sur grand écran | exception justifiée | Choix de la v2 validé par Med : le parcours se fait au seul défilement, sans bouton. Les sauts de salle existent (commandes au focus, Début / Fin) pour le clavier. |
| NAV-04 « Vous êtes ici » | corrigé | « Salle n sur 5 · objet n sur N » en haut à droite, plus la mini-frise avec l'année. |
| NAV-07 Liens explicites | OK | « Aller directement à la salle 1 », « Revenir à l'entrée ». |
| NAV-12 Navigation cohérente | OK | En-tête et mini-frise toujours au même endroit. |

## 7. Retour d'information (FBK)

| ID | Statut | Ce qui est fait |
|---|---|---|
| FBK-01 Réponse en 0,1 s | OK | Le décor bouge dès le premier cran. |
| FBK-02 Moins d'une seconde | OK | Glissement de l'arrêt doux : 320 à 950 ms selon la distance ; il peut être interrompu. |
| FBK-05 Pas de saut de mise en page | corrigé | Les images ont `width` / `height` : la place est réservée avant le chargement. |
| FBK-07 Ne pas changer trop vite | corrigé | C'est le cœur de la v3 : paliers plus longs, proportionnels au texte, et arrêt doux sur chaque objet. |
| FBK-08 Statut pour les technologies d'assistance | OK | Région `aria-live` : chaque cartel est lu en entier (texte long ou court selon l'écran). |

## 8. Boutons et cibles (BTN)

| ID | Statut | Ce qui est fait |
|---|---|---|
| BTN-01 Taille des cibles | OK | Commandes clavier et « Revenir à l'entrée » : 44 à 48 px de haut. |
| BTN-04 Bouton = action, lien = navigation | OK | Lien d'évitement en `a`, commandes en `button`. |
| BTN-05 Libellés en verbe | OK | « Revenir à l'entrée », « Mettre les animations en pause ». |
| BTN-07 États | OK | Survol, focus, pressé (`aria-pressed` pour la pause). |
| BTN-08 Focus visible | OK | Contour 3 px, couleur adaptée au thème. |
| BTN-11 Pas seulement au survol | OK | Rien ne dépend du survol (supprimé en v2). |
| BTN-12 Pas de glisser obligatoire | OK | Aucun glisser. |

## 9. Mouvement (MOT)

| ID | Statut | Ce qui est fait |
|---|---|---|
| MOT-01 Le mouvement communique | OK | Marche vers la gauche = avancer dans la galerie ; année traversée = changer d'époque ; effacement = souvenir qui s'en va. |
| MOT-02 Durées courtes | OK | Glissements 320–950 ms (déplacements longs, rares) ; transitions d'interface 300–400 ms. Le reste suit le défilement, sans durée propre. |
| MOT-03 Sorties plus rapides | OK | Le cartel sortant disparaît sur une distance plus courte que l'entrée du suivant (fondu 0,12 → 0,45 de part et d'autre). |
| MOT-04 Accélération / décélération | corrigé | Arrêt doux en décélération (ease-out) ; pas au clavier en ease-in-out ; mécaniques en smoothstep. |
| MOT-06 Un mouvement principal à la fois | OK | Sur un palier, seul le décor glisse lentement ; entre deux objets, la mécanique bouge et les cartels changent. |
| MOT-07 Le mouvement suit le geste | OK | Tout suit le défilement ; la position lissée rattrape le doigt ou la molette en environ 0,2 s ; le glissement de l'arrêt doux s'arrête dès qu'on touche la molette, l'écran, le clavier ou la souris. |
| MOT-08 Mouvement réduit | OK | Ni lissage, ni arrêt doux, ni glissement latéral, ni zoom, ni traînées ; les objets changent d'un coup. Captures `reduit-*`. |
| MOT-09 Pas plus de 3 flashs par seconde | corrigé | Flash de collision de la salle 3 très adouci (bloom ×0,08 au lieu de ×0,35, éclat ×0,12 au lieu de ×0,45, couleur ×0,25 au lieu de ×0,7) ; il ne se produit qu'une fois par passage entre deux objets, donc jamais 3 fois par seconde à vitesse normale. |
| MOT-10 Pouvoir mettre en pause | corrigé | Les particules, le grain et la pastille animée bougent en continu : nouvelle pause (touche P, et bouton dans les commandes au focus). En mouvement réduit, tout est déjà arrêté. Limite : pas de bouton de pause visible à la souris, pour garder le « sans bouton » de la v2 (à valider avec Med). |
| MOT-11 Pas de déclencheurs vestibulaires | exception justifiée | La plongée zoome dans l'écran et la marche est une parallaxe : c'est l'expérience voulue. Elle reste légère (décor lointain 3,5 % de la largeur, mécanique 8 %, sur toute une salle), toujours dans le sens du défilement, et entièrement coupée en mouvement réduit. |
| MOT-12 Pas d'information portée par le seul mouvement | OK | Tout ce qui bouge a son équivalent en texte (cartels, « Salle n », année). |
| MOT-13 Jetons de mouvement | OK | Une seule courbe de lissage, une seule loi de durée pour les glissements, fondus partagés (`cartelVis`). |
| MOT-14 Propriétés légères | OK | `transform`, `translate`, `opacity` ; aucune propriété de mise en page animée. 60 i/s non mesurés sur une vraie carte graphique (voir « à faire »). |

## 10. Défilement (SCR)

| ID | Statut | Ce qui est fait |
|---|---|---|
| SCR-01 Priorité en haut | OK | Titre et promesse sur le premier écran. |
| SCR-02 Raison de défiler | OK | Indication « Faites défiler pour entrer », frise qui sort de l'écran à droite. |
| **SCR-03 Ne pas détourner le défilement** | **exception justifiée** | Exception demandée : expérience de narration construite autour du défilement (le défilement vertical fait marcher vers la gauche, les objets s'arrêtent). Toutes les conditions de la règle sont appliquées : **progression visible** (mini-frise 2006 → 2046, année, « Salle n sur 5 · objet n sur N ») ; **réversible à tout moment** (remonter remet exactement le même état ; l'arrêt doux ramène sur l'objet précédent quand on remonte ; testé) ; **fluide** (position lissée à chaque image, rien n'est animé hors transform / opacity) ; **version mouvement réduit sans effet** (ni lissage, ni arrêt doux, ni marche latérale). Le défilement lui-même reste natif : la molette n'est jamais bloquée ni ralentie, un défilement rapide traverse plusieurs objets (testé : 25 crans d'affilée). |
| SCR-04 Pas de contenu caché par le fondu au défilement | corrigé | Le cartel est entièrement visible sur tout son palier, qui dure 6 à 14 crans, et il apparaît dès le début du mouvement qui y mène. L'arrêt doux pose toujours la page sur un palier, jamais au milieu d'un fondu. |
| SCR-05 Orientation sur les longues pages | corrigé | Repère salle / objet ajouté ; mini-frise ; Début / Fin et commandes pour revenir. |
| SCR-06 Pas de zone de défilement imbriquée | OK | Une seule zone de défilement. |
| SCR-09 Pas de défilement automatique | OK | Rien n'avance tout seul ; l'arrêt doux ne fait que finir un mouvement commencé par le visiteur, sur 1 à 6 crans au plus. |
| SCR-13 Position et retour | OK | Ancres `#salle-1` à `#sortie` ; le focus va sur le titre de la salle. |

## 11. Accessibilité (A11Y)

| ID | Statut | Ce qui est fait |
|---|---|---|
| A11Y-01 Textes alternatifs | corrigé | Les 21 images ont un texte alternatif qui décrit ce qu'on voit (vérifié par le script). Le décor des médias est `aria-hidden`. |
| A11Y-03 Structure | OK | `main`, `section` par salle, `article` par cartel, `figure` / `figcaption` pour l'image et son crédit. |
| A11Y-04 Ordre de lecture | OK | Ordre du code : étiquette, date, titre, image, texte, raison. La mise en page utilise des zones de grille sans changer cet ordre. |
| A11Y-06 Orientation | OK | Aucune orientation imposée. |
| A11Y-07 Reflow à 320 px | à faire | Mise en page mobile testée à 390 px ; 320 px non mesuré. |
| A11Y-08 Tout au clavier | OK | Testé : les 21 objets au clavier, aller-retour, Début / Fin, commandes, pause. |
| A11Y-10 Lien d'évitement | OK | « Aller directement à la salle 1 ». |
| A11Y-11 Titre de page | OK | |
| A11Y-12 Ordre du focus | OK | Après un saut, le focus va sur le titre de la salle. |
| A11Y-13 Focus non masqué | OK | Les commandes au focus s'affichent au-dessus de tout. |
| A11Y-14 Nom = libellé visible | OK | |
| A11Y-16 Langue | corrigé | `lang="fr"` ; le mot arabe de l'illustration de 2029 est dans une image, décrit par le texte alternatif. |
| A11Y-17 Comportement prévisible | OK | Le focus ne déclenche qu'un retour à la salle de l'élément focalisé. |
| A11Y-21 Nom, rôle, valeur | OK | Bouton de pause avec `aria-pressed`. |
| A11Y-22 Tester avec de vrais outils | à faire | Tests automatiques et clavier faits ; pas de test avec NVDA, VoiceOver ni TalkBack. |

## 12. Mobile (MOB)

| ID | Statut | Ce qui est fait |
|---|---|---|
| MOB-01 Mobile d'abord, pas seulement | OK | Chaque salle a sa composition mobile ; desktop montre le texte long, mobile le texte court. |
| MOB-03 Pouce | OK | Rien à toucher. |
| MOB-04 Lisible sans zoom | corrigé | Texte de cartel à 16 px sur mobile (14 px en v2) ; zoom non bloqué. |
| MOB-06 Éléments fixes petits | OK | En-tête 52 px et mini-frise 30 px. |
| MOB-08 Réglages système | OK | Mouvement réduit respecté. |
| MOB-09 Performance | corrigé | Photos en WebP de 5 à 177 Ko (toutes ≤ 200 Ko), dimensions réservées. |
| MOB-10 Pas de fenêtre surgissante | OK | |
| (consigne) Aucun cartel ne masque la mécanique | corrigé | Vérifié automatiquement à chaque objet des salles 1 à 4 : l'objet actif (roue, rail, grille, bourgeon) n'est jamais sous le cartel, desktop et mobile. |

## 13. Contenu (TXT)

| ID | Statut | Ce qui est fait |
|---|---|---|
| TXT-01 Langage clair | OK | Textes repris tels quels du contenu fourni ; sigles expliqués dans le texte (CERN, LIGO, NIF). |
| TXT-02 Mots importants en tête | OK | |
| TXT-04 Casse de phrase | OK | Titres et boutons en casse de phrase. |
| TXT-06 Vocabulaire constant | OK | « Archive », « Souvenir du futur », « reconstitution » partout. |
| TXT-07 Texte concis | exception justifiée | Les textes longs (60 à 80 mots) sont demandés par le contenu v3 ; ils ne s'affichent que sur grand écran, le mobile garde le texte court. |
| TXT-11 Dates compréhensibles | OK | « 24 août 2006 », mois en toutes lettres. |
| TXT-12 Pas de « cliquez ici » | OK | Aucune consigne liée à un geste ou une position. |

## Exception : les souvenirs effacés de 2043 et 2046 (COL-01, SCR-04)

Le texte de 2043 est très abîmé et celui de 2046 presque illisible : c'est le propos de la salle 5. Pour que personne ne perde l'information :
- l'étiquette « Souvenir du futur », l'année et la mention « Fragment de mémoire » restent toujours nettes (contraste mesuré, voir le tableau) ;
- le texte complet reste dans le HTML (copie lue par les lecteurs d'écran) et est annoncé en entier par `aria-live` ;
- 2038 et 2041 restent pleinement lisibles.

## Contraste mesuré

Pire valeur trouvée sous chaque type de texte, pour chaque médium (3 % des pixels les plus défavorables écartés pour l'anticrénelage). Seuil : 4,5:1, ou 3:1 pour les titres de 24 px et plus.

| Médium | Texte | Desktop | Mobile |
|---|---|---|---|
| Journal (salle 1) | au musée parce que | 14,75:1 | 14,75:1 |
| Journal (salle 1) | crédit | 9,46:1 | 9,46:1 |
| Journal (salle 1) | date | 9,46:1 | 9,46:1 |
| Journal (salle 1) | mention | 9,46:1 | 9,46:1 |
| Journal (salle 1) | nom du journal | 14,75:1 | 14,75:1 |
| Journal (salle 1) | texte | 14,75:1 | 14,75:1 |
| Journal (salle 1) | titre | 14,75:1 | 14,75:1 |
| Journal (salle 1) | étiquette | 14,75:1 | 14,75:1 |
| Télévision (salle 2) | au musée parce que | 12,85:1 | 12,85:1 |
| Télévision (salle 2) | crédit | 10,43:1 | 9,84:1 |
| Télévision (salle 2) | date | 15,36:1 | 15,36:1 |
| Télévision (salle 2) | horloge | 10,0:1 | 7,98:1 |
| Télévision (salle 2) | logo chaîne | 10,91:1 | 10,39:1 |
| Télévision (salle 2) | mention | 7,97:1 | 8,14:1 |
| Télévision (salle 2) | texte | 17,19:1 | 17,19:1 |
| Télévision (salle 2) | titre | 15,91:1 | 15,91:1 |
| Télévision (salle 2) | étiquette | 17,8:1 | 17,8:1 |
| Navigateur (salle 3) | adresse | 15,09:1 | 15,09:1 |
| Navigateur (salle 3) | au musée parce que | 13,24:1 | 13,24:1 |
| Navigateur (salle 3) | crédit | 13,98:1 | 13,98:1 |
| Navigateur (salle 3) | date | 13,25:1 | 13,25:1 |
| Navigateur (salle 3) | mention | 12,05:1 | 12,05:1 |
| Navigateur (salle 3) | texte | 15,52:1 | 15,52:1 |
| Navigateur (salle 3) | titre | 15,52:1 | 15,52:1 |
| Navigateur (salle 3) | étiquette | 17,8:1 | 17,8:1 |
| Notification (Vous êtes ici) | application | 12,79:1 | 12,65:1 |
| Notification (Vous êtes ici) | au musée parce que | 14,14:1 | 14,43:1 |
| Notification (Vous êtes ici) | crédit | 17,16:1 | 17,16:1 |
| Notification (Vous êtes ici) | date | 15,22:1 | 13,85:1 |
| Notification (Vous êtes ici) | mention | 12,79:1 | 12,33:1 |
| Notification (Vous êtes ici) | texte | 15,55:1 | 15,37:1 |
| Notification (Vous êtes ici) | titre | 16,57:1 | 14,75:1 |
| Notification (Vous êtes ici) | étiquette | 11,02:1 | 11,02:1 |
| Lunettes RA (salle 4) | au musée parce que | 9,39:1 | 11,52:1 |
| Lunettes RA (salle 4) | crédit | 9,64:1 | 11,18:1 |
| Lunettes RA (salle 4) | date | 9,75:1 | 9,58:1 |
| Lunettes RA (salle 4) | mention | 9,53:1 | 9,34:1 |
| Lunettes RA (salle 4) | texte | 10,26:1 | 11,64:1 |
| Lunettes RA (salle 4) | titre | 10,45:1 | 10,24:1 |
| Lunettes RA (salle 4) | étiquette | 9,64:1 | 9,47:1 |
| Fragment de mémoire (salle 5) | au musée parce que | 16,79:1 | 17,4:1 |
| Fragment de mémoire (salle 5) | crédit | 6,43:1 | 6,38:1 |
| Fragment de mémoire (salle 5) | date | 6,38:1 | 6,02:1 |
| Fragment de mémoire (salle 5) | mention | 6,27:1 | 6,31:1 |
| Fragment de mémoire (salle 5) | texte | 17,09:1 | 17,4:1 |
| Fragment de mémoire (salle 5) | titre | 16,48:1 | 16,65:1 |
| Fragment de mémoire (salle 5) | étiquette | 6,37:1 | 6,42:1 |

Limite de la mesure : elle compare la couleur du texte aux pixels réels du fond ; elle ne tient pas compte du flou ni des lettres qui manquent. Pour la salle 5, les valeurs du texte ne valent donc que pour 2038 et 2041 ; 2043 et 2046 sont volontairement dégradés (voir l'exception).

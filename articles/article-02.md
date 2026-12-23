---
title: "Une photo de chantier à 700 Ko : ce que j'ai mesuré en la réduisant à 78 Ko"
description: "Conversions réelles, octets réels : pourquoi redimensionner avant de convertir, et pourquoi le WebP peut sortir plus lourd que le JPEG d'origine."
tags: performance,webdev,tutorial,beginners
published: false
---

Une photo prise au téléphone arrive dans ma boîte. Le fichier fait 710 498 octets pour 2478 × 3501 pixels. Sur le site où elle va servir, elle s'affichera dans une colonne de 380 pixels de large.

Le navigateur du visiteur télécharge 8,7 millions de pixels pour en afficher environ 200 000. Sur un forfait mobile, dans une rue de Martigues où la 4G descend à deux barres, ce n'est pas un détail de maniaque : c'est le premier élément que le visiteur attend, donc c'est lui qui décide du temps de chargement perçu.

C'est cette photo qui sert aux mesures ci-dessous.

## Ce que j'ai mesuré, pas ce que je suppose

Deux outils présents sur n'importe quel Linux : `ffmpeg` pour le redimensionnement et le JPEG, `cwebp` pour le WebP. Les valeurs ci-dessous sont des tailles de fichiers relevées après conversion, pas des estimations.

| Fichier | Dimensions | Poids |
|---|---|---|
| Original | 2478 × 3501 | 710 498 o |
| JPEG, 1600 px de large, qualité 3 | 1600 × 2261 | 449 416 o |
| WebP, 1600 px, qualité 78 | 1600 × 2261 | 242 292 o |
| WebP, 1600 px, qualité 45 | 1600 × 2261 | 166 782 o |
| JPEG, 800 px, qualité 4 | 800 × 1130 | 130 238 o |
| WebP, 800 px, qualité 72 | 800 × 1130 | 78 056 o |

La dernière ligne est celle qui part sur le site : 78 Ko, neuf fois moins que l'original, pour une image affichée à 380 px de large. Même en doublant la largeur pour les écrans haute densité, on reste sous les 250 Ko.

```bash
cwebp -q 72 -resize 800 0 photo.jpg -o photo-800.webp
```

Le `0` dans `-resize 800 0` signifie « calcule la hauteur en gardant les proportions ». On n'a jamais à calculer un ratio à la main.

## Le piège : convertir ne veut pas dire alléger

J'ai refait le test sur une photo plus petite, déjà compressée par le téléphone : 1200 × 1600, 539 237 octets. Convertie en WebP qualité 80, sans redimensionnement, elle sort à 676 020 octets. Plus lourde de 25 % que le JPEG d'origine.

Ce n'est pas un bug. Le téléphone avait déjà choisi un compromis agressif ; lui demander une qualité 80 sur une image de cette taille revient à ajouter de l'information que la source n'a plus. La conversion n'a rien inventé, elle a arrêté de jeter.

Deux conséquences. On redimensionne **avant** de convertir, jamais l'inverse. Et on compare les octets au lieu de croire le format : si le WebP sort plus gros que le JPEG à l'arrivée, on garde le JPEG.

## L'ordre des opérations qui marche

1. Lire les dimensions réelles avec `ffprobe`, pas celles annoncées par le client.
2. Choisir la largeur d'affichage cible et la doubler pour les écrans denses.
3. Redimensionner, encoder en WebP, regarder le poids.
4. Au-dessus de 150 Ko, baisser la qualité par paliers de 5 et vérifier à l'œil sur un détail net — un texte, un bord de meuble.

Sur douze photos, l'opération prend vingt minutes avec une boucle shell.

## Trois attributs qui comptent autant que le poids

`width` et `height` sur chaque image : sans eux, le navigateur ne sait pas quelle place réserver et le texte saute quand l'image arrive. C'est ce que mesure le CLS, dont web.dev fixe le seuil recommandé à 0,1 ou moins.

`loading="lazy"` sur les images sous la ligne de flottaison : le navigateur repousse leur téléchargement jusqu'à ce qu'elles approchent de l'écran. Jamais sur l'image principale, qui doit partir tout de suite.

`alt` descriptif, même court : ce n'est pas du poids, c'est ce qui rend la photo utilisable par un lecteur d'écran et par la recherche d'images.

## Le poids de page, pas seulement celui du fichier

Une page d'accueil de vitrine, c'est une bannière, trois ou quatre photos, un logo. Avec la méthode ci-dessus, l'ensemble reste sous 500 Ko d'images. Les douze photos d'origine, elles, pèsent 8,5 Mo : 710 498 octets × 12, l'arithmétique suffit.

Sur un forfait mobile à 3 Go par mois, c'est de la data que le client paie.

Côté référencement, restons précis. Google utilise la version mobile du contenu d'un site, explorée avec son agent pour smartphone, pour l'indexation et le classement — c'est écrit noir sur blanc dans la documentation de Google Search Central sur l'indexation orientée mobile. Le poids des images joue donc sur l'expérience mobile et sur le LCP. Des images légères ne font pas monter un site sans contenu ; elles empêchent un bon contenu d'être puni par trente secondes de chargement.

## Le contrôle que je fais à la livraison

Un chiffre de poids ne remplace pas une mesure de terrain. Ouvrez votre site sur votre téléphone, en 4G et pas en Wi-Fi, et chronométrez jusqu'à ce que la photo principale soit nette. Au-delà de trois secondes, le problème est très probablement dans les images.

Et si vous ne devez retenir qu'une chose : redimensionner d'abord, convertir ensuite, mesurer à chaque fois.

---

<!-- prêt à publier, NON publié -->

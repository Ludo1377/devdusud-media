---
title: "98/100 sur PageSpeed et un site qui rame : données de labo contre données de terrain"
description: "Lighthouse mesure une machine idéale, CrUX mesure vos visiteurs. Pourquoi les deux chiffres divergent, et lequel des deux il faut corriger."
tags: performance,webdev,codequality,beginners
published: false
---

C'est un classique : un site à 98 sur 100 en mobile sur PageSpeed Insights, et un client qui explique que « ça met une éternité » sur son téléphone, en 4G, devant son dépôt. Les deux informations sont vraies. Elles ne parlent pas de la même chose.

C'est la confusion la plus fréquente autour des Core Web Vitals : on optimise le chiffre vert, le client constate toujours la lenteur, et personne ne comprend pourquoi.

## Les seuils, une fois pour toutes

web.dev, la documentation de référence de Google sur le sujet, fixe trois métriques et trois seuils. Le LCP mesure le chargement : il doit survenir dans les 2,5 secondes suivant le début du chargement de la page. L'INP mesure la réactivité : 200 millisecondes ou moins. Le CLS mesure la stabilité visuelle : 0,1 ou moins.

Et surtout, ce que la même page précise : pour considérer que ces seuils sont tenus pour la majorité des utilisateurs, on les mesure au 75ᵉ percentile, séparément sur mobile et sur ordinateur. Pas au meilleur essai, pas à la moyenne, pas sur votre machine.

L'INP a remplacé le FID comme métrique stable en 2024.

## Deux outils, deux réalités

Lighthouse, celui qui produit le score sur 100, tourne dans un environnement contrôlé : un appareil émulé, un réseau défini, aucun cache, aucun autre onglet ouvert. web.dev appelle ça les données de labo. L'intérêt est la reproductibilité : deux exécutions donnent à peu près le même résultat, ce qui permet de comparer avant et après une correction.

Les données de terrain viennent des vrais visiteurs, agrégées par Google dans le Chrome User Experience Report (CrUX), publiées sous forme de distribution sur 28 jours. Ce n'est pas un chiffre isolé : pour un même site, certains visiteurs chargent en une seconde, d'autres beaucoup plus lentement, et CrUX contient toute la distribution.

Un score de 100 en labo veut dire « cette page est rapide sur un téléphone émulé, avec un réseau correct, sans onglet concurrent ». Ça ne dit rien de la 4G à deux barres, ni du téléphone d'entrée de gamme qui exécute trois scripts de suivi avant d'afficher le titre.

## Pourquoi les deux divergent autant

Le matériel : un Lighthouse lancé sur un ordinateur récent émule un mobile, mais pas un processeur bridé par la chaleur ni une mémoire saturée.

Les scripts tiers : un module de réservation, un widget d'avis, un pixel publicitaire. Ils n'apparaissent pas toujours dans le test de labo. Sur le terrain, ils sont là.

La géographie : un serveur à Francfort et un visiteur à Fos-sur-Mer, ce n'est pas la même latence qu'un test lancé à côté du serveur.

## Ce que je regarde en premier

Quand un client m'appelle pour un site lent, j'ouvre deux choses : le rapport de terrain dans la Search Console, et le poids réel de la page.

Si le site reçoit peu de visites, les données de terrain peuvent manquer pour une URL ; on regarde alors le niveau du site entier.

Ensuite, une seule question : quel est l'élément LCP ? C'est presque toujours une image de bannière, un titre, ou un bloc de texte. Une fois nommé, on sait quoi corriger, et on arrête d'optimiser au hasard.

## Un exemple mesuré, pas un score

Ma propre page d'accueil, en HTML écrit à la main, pèse 26 894 octets, avec une feuille de style et deux scripts. Mesurée aujourd'hui en trois passes :

```bash
curl -s -o /dev/null -w "%{time_starttransfer}\n" https://example.fr/
```

Le temps jusqu'au premier octet tourne autour de 132 millisecondes. Ce n'est pas un Core Web Vital, mais ça donne l'ordre de grandeur : quand le HTML est petit et servi par un CDN, le LCP dépend presque entièrement des images et des polices, pas du serveur.

À l'inverse, 1,2 Mo d'image, c'est 9,6 Mbit à télécharger : à 2 Mbit/s, presque cinq secondes rien que pour la bannière, avant même que le reste de la page commence. Aucun score Lighthouse ne change cette arithmétique.

## L'ordre de correction qui fonctionne

1. Réduire l'image LCP : largeur adaptée, format moderne, poids affiché à l'écran.
2. Réserver la place de chaque image avec `width` et `height`, pour que le CLS ne s'envole pas quand elle arrive.
3. Charger les polices avec `font-display: swap`, et se limiter à deux graisses.
4. Différer les scripts non critiques, en commençant par ceux qui ne servent à rien sur la page d'accueil.
5. Remesurer sur le terrain, pas seulement en labo, et attendre : les données CrUX portent sur 28 jours.

Le point 5 est le plus frustrant. Après une correction, le score Lighthouse bouge tout de suite ; les données de terrain mettent des semaines à suivre. Un client qui vérifie le lendemain voit l'ancien chiffre.

Un score de labo est un outil de travail, pas un résultat : il sert à savoir si une modification a amélioré quelque chose, à machine constante. La note qui compte est celle que vivent les visiteurs, au 75ᵉ percentile, sur mobile. Et un site rapide ne compense pas un site vide : la vitesse est une condition, pas un contenu.

---

<!-- prêt à publier, NON publié -->

---
title: "Un artisan de Martigues n'a pas besoin de SEO : il a besoin d'une fiche et d'une adresse"
description: "Ce que Google utilise réellement pour le classement local, le balisage LocalBusiness minimal, et pourquoi une page par commune ne sert à rien sans contenu."
tags: marketing,webdev,beginners,tutorial
published: false
---

« Il faudrait faire du SEO. » La phrase ne veut rien dire pour un plombier de Martigues, un paysagiste de Fos ou une coiffeuse d'Istres. Ce dont ils ont besoin est plus étroit : apparaître quand quelqu'un tape « plombier Martigues » ou « coiffeur près de moi », sur un téléphone, à dix minutes de chez eux.

Ce n'est pas le même métier que le référencement national. Google le documente lui-même : le classement local repose sur trois critères — la pertinence, la distance et la notoriété. Pertinence : à quel point la fiche correspond à la recherche. Distance : l'écart entre l'établissement et la position de celui qui cherche. Notoriété : ce que Google sait de l'entreprise, avis et citations comprises.

Deux de ces trois critères ne se codent pas. La distance, on ne la change pas. La notoriété, elle se construit dans le temps. Reste la pertinence, et c'est là qu'un site bien fait sert à quelque chose.

## La fiche d'établissement passe avant le site

Pour une recherche locale, la fiche Google Business Profile s'affiche au-dessus des résultats naturels. Un artisan sans fiche n'existe pas dans ce bloc, quel que soit son site.

Trois choses comptent. La catégorie principale, choisie précisément : « plombier » et « entreprise de plomberie » ne drainent pas les mêmes requêtes. L'adresse et le numéro de téléphone, identiques partout sur le web — site, fiche, annuaires, pages jaunes. Et les photos récentes, de vraies photos de chantier, pas des visuels de banque d'images.

Le nom de l'établissement ne se bricole pas : ajouter « plombier Martigues pas cher » au nom de l'entreprise est contraire aux règles de Google et expose la fiche à une suspension. Le nom, c'est le nom.

## Le balisage, une fois, correctement

Un site d'artisan a besoin d'un seul bloc de données structurées, sur l'accueil et la page de contact : un `LocalBusiness` — ou l'un de ses sous-types, comme `Plumber`, `Electrician`, `BeautySalon`.

La documentation de Google Search Central est claire sur les propriétés obligatoires : `name` et `address`, cette dernière en `PostalAddress`. Le reste est recommandé, et plus vous en donnez, meilleur est le résultat.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Plumber",
  "name": "Artisan Exemple",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "12 rue de la République",
    "addressLocality": "Martigues",
    "postalCode": "13500",
    "addressCountry": "FR"
  },
  "telephone": "+33 4 42 00 00 00",
  "areaServed": ["Martigues", "Fos-sur-Mer", "Istres", "Port-de-Bouc"],
  "openingHours": "Mo-Fr 08:00-18:00",
  "url": "https://example.fr/"
}
</script>
```

Deux pièges. Le numéro de téléphone doit être identique à celui de la fiche, chiffre pour chiffre : un numéro différent crée deux entités aux yeux de Google. Et le balisage doit décrire ce qui est visible sur la page : annoncer une adresse à Martigues sur un site qui n'en affiche aucune est une incohérence, pas une optimisation.

## Le mobile n'est pas une version, c'est la version

Google utilise la version mobile du contenu d'un site, explorée avec son agent pour smartphone, pour l'indexation et le classement. C'est écrit dans la documentation sur l'indexation orientée mobile.

Conséquence concrète pour un artisan : si son numéro de téléphone ou son formulaire n'apparaît pas sur la version mobile, ce contenu n'est pas pris en compte. Sur un site vitrine, le téléphone cliquable en haut de page est l'élément le plus rentable de tout le site — plus que n'importe quel paragraphe optimisé.

## Les pages par commune : à faire, ou pas

La tentation est de générer quinze pages, une par ville du pourtour de l'étang de Berre, avec le même texte et le nom de la commune remplacé. Ça ne trompe plus personne depuis longtemps, et ça se voit à l'œil nu quand on ouvre deux pages côte à côte.

Une page locale a du sens si elle contient quelque chose de local : un chantier réel, une contrainte du terrain, un délai de déplacement, une photo prise sur place. Trois pages utiles valent mieux que quinze pages vides, et c'est aussi plus honnête vis-à-vis du visiteur qui tombe dessus.

## Ce qui se mesure

Pas le trafic global : les appels et les demandes de devis. Un site d'artisan qui reçoit 40 visites par mois et trois demandes de devis fait mieux qu'un site à 400 visites et zéro contact.

Trois indicateurs suffisent, tous dans la fiche et la Search Console : le nombre d'appels depuis la fiche, le nombre d'itinéraires demandés, et les requêtes qui déclenchent l'affichage du site. Si les trois montent sur trois mois, le travail paie. Si les appels montent mais que le site ne convertit pas, le problème est sur la page, pas dans le référencement.

## L'ordre de travail que je suis

1. La fiche : catégorie, adresse, téléphone, horaires, photos récentes.
2. Le site : téléphone cliquable, formulaire testé, une page par service réel.
3. Le balisage `LocalBusiness` avec les mêmes données que la fiche.
4. Les pages locales, seulement là où il y a du contenu local.
5. Le suivi des appels et des demandes, chaque mois.

Aucune de ces étapes ne promet une première place. Elles garantissent qu'un artisan est trouvé quand quelqu'un cherche son métier à côté de chez lui, ce qui est l'objectif réel.

---

<!-- prêt à publier, NON publié -->

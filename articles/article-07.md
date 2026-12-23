---
title: "Un contrat de maintenance à 300 € par an : ce qu'il couvre, ce qu'il ne peut pas promettre"
description: "25 € par mois pour un site d'artisan : ce que je mets dedans, ce que j'exclus du devis, et les trois promesses qu'un contrat de maintenance ne doit jamais contenir."
tags: entrepreneur,devops,webdev,marketing
published: false
---

300 € par an, c'est 25 € par mois. Pour le développeur qui signe, c'est une ligne de revenu récurrente qui ne se négocie plus chaque hiver. Et pour les deux, c'est le contrat le plus mal compris du métier.

Voici ce que j'ai mis dans le mien, et ce que j'en exclus volontairement.

## Ce que couvre réellement une maintenance annuelle

Quatre postes, et ils sont tous techniques.

**Les mises à jour.** Un site WordPress, un thème et quelques extensions, c'est une surface qui bouge tous les mois. Le travail n'est pas de cliquer sur « mettre à jour », c'est de vérifier après : la page d'accueil, le formulaire, une page interne, et de restaurer si ça casse. Une mise à jour non testée est une panne programmée.

**Les sauvegardes.** Fichiers et base, automatiquement, hors du serveur. Une sauvegarde qui vit sur le même disque que le site ne protège de rien : le jour où le disque lâche, les deux disparaissent ensemble.

**La surveillance.** Un contrôle qui frappe l'URL toutes les cinq minutes et alerte en cas de code d'erreur ou de certificat expiré. Ça ne répare rien, ça évite de découvrir la panne par un client mécontent trois jours plus tard.

**Les petites modifications.** Changer un horaire, remplacer une photo, corriger un numéro. C'est ce que le client appelle « la maintenance », alors que c'est la partie la moins technique. Un forfait annuel doit dire combien de demandes il inclut, sinon il devient un abonnement à travail illimité.

Chez moi, ces quatre postes sont dans l'offre de maintenance annuelle à 300 €, avec les mises à jour, les sauvegardes, la surveillance et les petites modifications listées noir sur blanc. Les formules mensuelles à 200, 350 et 500 € ajoutent du contenu, des avis clients et de l'animation de réseaux sociaux — ce n'est plus de la maintenance, c'est de la gestion.

## Ce que le contrat doit exclure explicitement

Un contrat qui ne dit pas ce qu'il exclut sera lu comme incluant tout. Trois exclusions, écrites, évitent les discussions de novembre.

**La création de contenu.** Rédiger une page, retoucher dix photos, écrire une newsletter : ce n'est pas de la maintenance, c'est de la production. Ça se facture au projet ou au forfait mensuel.

**Les évolutions fonctionnelles.** Ajouter une réservation, un paiement en ligne, un espace client : ce sont des développements. Un site vitrine à 1 500 € n'a pas de réservation, et le contrat de maintenance ne la crée pas.

**Le nettoyage après piratage.** Un site infecté demande une intervention d'urgence, pas une mise à jour. Mon dépannage commence à 150 €, et une désinfection se chiffre à part.

## Les trois promesses à ne jamais écrire

Elles sont sur tous les devis du marché, et elles sont fausses.

**« Zéro panne ».** Aucun hébergeur, aucun développeur, aucun contrat ne garantit l'absence de panne. On peut garantir une surveillance et un délai d'intervention, pas l'absence d'incident.

**« Première page de Google ».** Le référencement dépend de concurrents qui travaillent aussi, d'algorithmes qui changent, et de la distance pour une recherche locale. Un contrat de maintenance peut inclure le suivi et les corrections techniques ; il ne peut pas vendre un classement.

**« Site à jour, donc sécurisé ».** Les mises à jour ferment des failles connues. Elles ne protègent ni d'un mot de passe faible, ni d'une extension abandonnée, ni d'un poste infecté qui détient les accès.

## Comment le rendre rentable sans mentir

Un contrat à 25 € par mois n'est rentable que s'il est automatisé. Trois scripts suffisent.

```bash
# contrôle de disponibilité : code HTTP et temps de réponse
curl -s -o /dev/null -w "%{http_code} %{time_total}\n" https://example.fr/
```

Ce contrôle, lancé par un cron toutes les cinq minutes, avec une alerte envoyée par le même canal que le reste de mes automatisations, remplace la vérification manuelle. Le reste est humain : lire l'alerte, regarder, décider.

Les sauvegardes se font avec `tar` et un dump de base, poussés vers un stockage distant. Le point qui compte n'est pas la copie, c'est **le test de restauration** : une fois par trimestre, je restaure sur un sous-domaine et je vérifie que le site s'affiche. Une sauvegarde jamais restaurée est une hypothèse.

Les mises à jour se font sur une copie, puis en production une fois vérifiées. Quand tout va bien, l'essentiel du temps passe dans la vérification, pas dans la mise à jour — et c'est cette régularité qui rend le forfait tenable.

## Ce que le client doit savoir signer

Un contrat honnête tient en une page : ce qui est fait, à quelle fréquence, en combien de temps je réponds, ce qui n'est pas inclus, et comment on arrête.

Pour l'artisan, la bonne question n'est pas « combien ça coûte » mais « qu'est-ce qui se passe le jour où mon site tombe ». Si la réponse est un numéro et un délai, le contrat a une valeur. Si c'est « envoyez un mail, on verra », il paie une assurance qui ne couvre rien.

---

<!-- prêt à publier, NON publié -->

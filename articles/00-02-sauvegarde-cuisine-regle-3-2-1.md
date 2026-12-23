---
title: "Sauvegarder ses fichiers sans rien comprendre à l'informatique : la règle 3-2-1 expliquée avec une cuisine"
published: false
tags: beginners, tutorial, productivity, tools
---

![La règle 3-2-1 de la sauvegarde, illustrée](https://raw.githubusercontent.com/Ludo1377/devdusud-media/main/sauvegarde-3-2-1.png)

Imaginez une grand-mère qui a écrit, à la main, la seule copie de sa recette de tarte aux pommes. Elle la range dans un tiroir de la cuisine. Un dégât des eaux, et la recette disparaît. Votre ordinateur, c'est pareil : une panne, un virus, un vol, et vos photos, vos devis et vos factures partent avec.

La réponse tient en une règle, connue des professionnels sous le nom de **3-2-1**.

## La règle, en clair

- **3** copies de ce qui compte.
- **2** supports différents (par exemple le disque de l'ordinateur et un disque externe).
- **1** copie hors de chez vous (un cloud chiffré, ou un disque confié à quelqu'un d'autre).

Pourquoi trois copies ? Parce qu'une seule copie est en danger au premier accident. Pourquoi deux supports ? Parce qu'un même défaut peut toucher deux disques identiques. Pourquoi une copie ailleurs ? Parce qu'un incendie, un cambriolage ou une panne d'alimentation touchent tout ce qui est à la même adresse.

```mermaid
flowchart LR
    O[Votre ordinateur] -->|copie 1| D[Disque externe chez vous]
    O -->|copie 2| C[Cloud chiffré]
    D -->|copie 3, tous les mois| L[Disque chez un proche ou au bureau]
```

## Ce qu'on sauvegarde vraiment

Tout ne mérite pas une sauvegarde. Concentrez-vous sur ce qui ne se retrouve pas ailleurs :

- vos **documents** (devis, factures, courriers, contrats) ;
- vos **photos et vidéos** de famille ;
- les **exports** de vos outils (tableur de clients, carnet d'adresses) ;
- vos **mots de passe**, dans un gestionnaire qui peut être exporté.

Ne sauvegardez pas le système d'exploitation ni les logiciels : on les réinstalle.

## La méthode, pas à pas

1. **Rassemblez vos dossiers importants** dans un même endroit, par exemple « Mes documents » ou « Mes photos ». Une seule source à sauvegarder.
2. **Première copie** : branchez un disque externe et copiez-y le dossier. Gardez-le déconnecté une fois la copie finie : un disque toujours branché peut être touché par un virus.
3. **Deuxième copie** : un service de stockage en ligne qui chiffre vos fichiers avant l'envoi. Vérifiez qu'il chiffre bien de votre côté.
4. **Troisième copie** : une fois par mois, mettez à jour le disque externe et emportez-le chez un proche, ou rangez-le ailleurs que dans la même pièce.

Les étapes 2 et 3 peuvent être automatisées. L'étape 4, elle, demande de la discipline : c'est elle qui protège contre le sinistre qui touche tout le logement.

## La sauvegarde qui ne se teste pas ne compte pas

C'est l'erreur la plus fréquente : croire qu'on est protégé parce que le logiciel dit « sauvegarde terminée ». Faites le test une fois par trimestre :

- [ ] Ouvrez une photo ou un document pris au hasard dans la copie.
- [ ] Vérifiez qu'il s'ouvre et qu'il est à jour.
- [ ] Notez la date du test dans votre agenda.

## Un exemple de rythme simple

| Quand | Quoi | Combien de temps |
|---|---|---|
| Chaque semaine | Vérifier que le cloud a bien reçu les nouveaux fichiers | 2 minutes |
| Chaque mois | Mettre à jour le disque externe | 10 minutes |
| Chaque trimestre | Ouvrir un fichier au hasard pour tester la restauration | 5 minutes |

## Testez-vous

**Question 1.** Combien de copies recommande la règle 3-2-1 ?
a) une b) deux c) trois

*Réponse : c.*

**Question 2.** Pourquoi garder le disque externe déconnecté ?
a) pour économiser la batterie b) pour qu'un virus ne puisse pas l'atteindre pendant qu'il est branché

*Réponse : b.*

Quelle est la chose que vous auriez le plus de mal à remplacer, si votre ordinateur disparaissait demain ? Dites-le en commentaire : c'est par là qu'on commence.

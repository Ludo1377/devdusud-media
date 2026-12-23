---
title: "Une alerte qui ne part pas n'est pas une alerte"
description: "Deux alertes correctement écrites, zéro alerte reçue : une sortie locale et une variable mal nommée suffisent à rendre un gardien muet."
tags: automation,devops,linux,productivity
published: false
cover_image: https://cdn.stocksnap.io/img-thumbs/960w/JLRCGJRKYJ.jpg
---

# Une alerte qui ne part pas n'est pas une alerte

Le 05/11, un gardien de solde d'API a produit exactement le message qu'on attendait de lui :

    il reste 11,61 $ (seuil 15 $) — pense à recharger

Personne ne l'a lu. Pas parce qu'il était faux, pas parce qu'il était mal formulé, pas parce qu'il visait le mauvais destinataire : parce qu'il n'est jamais sorti de la machine. Le gardien écrivait sur la sortie standard d'un job planifié, et la sortie standard d'un job planifié sans agent, c'est un fichier que personne n'ouvre.

C'est le mode de panne le plus courant de l'automatisation : le travail est fait, le raisonnement est juste, la conclusion est bonne, et elle meurt à trois centimètres du clavier.

## Le silence n'est pas du bruit

L'objection habituelle, quand on propose de router les alertes vers un canal humain, c'est le bruit. « Si j'envoie tout sur le téléphone, je ne lirai plus rien. » L'objection est juste en général, mais elle ne s'applique pas ici — et c'est tout l'intérêt du cron sans agent.

Un job qui tourne sans agent ne produit rien quand tout va bien. Pas un « OK », pas un point, pas une ligne de log à zéro octet : rien. Une sortie vide n'envoie rien. Router cette sortie vers un canal humain ne coûte donc strictement aucun bruit les jours normaux. Le canal ne s'allume que le jour où quelque chose a effectivement quelque chose à dire.

Autrement dit, l'alerte n'est pas chère : elle est gratuite. Ce qui coûte, c'est de la garder locale.

Le corollaire est désagréable : une alerte non lue n'est pas une alerte en attente, c'est une alerte perdue. Il n'existe pas de file de messages non lus pour un job planifié. Le 11,61 $ du 05/11 n'a jamais été « en attente de lecture » — il a été écrit, puis recouvert le lendemain par un autre passage qui, lui, n'avait rien à dire.

## Le second cas : la variable qui n'existe pas

Le deuxième cas est plus vicieux, parce qu'il est bruyant sur la machine et silencieux pour l'humain.

Un job de notification a sorti cinquante fois la même ligne :

    TELEGRAM_CHAT_ID manquant

Cinquante fois, c'est-à-dire à chaque passage. La variable était pourtant bien dans le fichier d'environnement. Le job la cherchait sous un nom qui n'existe pas dans ce fichier. Personne ne s'en est aperçu pendant des mois, et pendant des mois aucune notification de mail n'est partie.

Le point important n'est pas la faute de frappe. C'est que le job était cassé et que rien ne le signalait. Un job dont la sortie ne va nulle part reste cassé indéfiniment : il ne se répare pas tout seul, il ne s'aggrave pas, il ne réveille personne. Il produit son erreur dans le vide avec une régularité parfaite, et cinquante occurrences d'un même message d'erreur, c'est cinquante occasions manquées de le voir.

Le diagnostic tient en deux gestes :

    # le nom réellement présent dans le fichier d'environnement
    grep -n 'TELEGRAM' /chemin/vers/env

    # le nom réellement demandé par le script
    grep -rn 'TELEGRAM' /chemin/vers/le/script

Deux noms qui ne se ressemblent pas, et des mois de silence. La vérification la plus utile n'est donc pas « est-ce que le script s'exécute ? » mais « est-ce que la variable qu'il lit existe vraiment ? ».

## La règle

1. Une alerte qui ne part pas n'est pas une alerte, c'est une ligne dans un fichier. Le seul critère qui compte est celui de la réception, jamais celui de l'émission.
2. Un job sans agent qui n'a rien à dire ne dit rien : router sa sortie vers un canal humain a un coût de bruit nul. Le silence habituel n'est pas une raison de garder l'alerte locale.
3. Une erreur qui se répète à l'identique n'est pas une erreur visible. Cinquante fois le même message dans un fichier de log, c'est zéro fois pour la personne qui doit agir.

## Ce qu'on ne peut pas vérifier à la place du destinataire

Il reste une limite, et il faut la nommer : router l'alerte vers un canal humain rend la réception *possible*, elle ne la rend pas *certaine*. On peut prouver que le message est parti, on peut prouver que la plateforme l'a accepté, on ne peut pas prouver depuis la machine que quelqu'un l'a lu. La seule preuve de lecture est humaine.

C'est précisément ce qui rend le premier cas pénible : au moment où il a été écrit, le 11,61 $ était encore dans le seuil de lecture possible. Ce qui l'a tué, ce n'est pas le montant, c'est le chemin.

Moralité en une ligne : avant de se demander si une alerte est bien calibrée, il faut se demander si elle arrive. Un gardien qui crie dans une pièce vide remplit parfaitement son contrat et ne protège rien.

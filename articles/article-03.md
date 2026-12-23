---
title: "Le formulaire de contact n'envoie rien : SPF, DKIM et DMARC sans mystère"
description: "Un formulaire qui affiche « message envoyé » peut n'envoyer aucun mail. Les trois enregistrements DNS à vérifier, et la raison pour laquelle Gmail a changé la règle en 2024."
tags: webdev,security,devops,tutorial
published: false
---

Le formulaire affiche « Merci, votre message est parti ». Le client voit la page de remerciement et passe à autre chose. Trois semaines plus tard, il découvre qu'il n'a reçu aucune des demandes envoyées par son site.

C'est la panne la plus sourde d'un site vitrine : rien ne casse, aucune erreur n'apparaît, et le prospect disparaît sans laisser de trace. La cause est presque toujours la même, et elle n'est pas dans le formulaire. Elle est dans la façon dont le domaine qui envoie est authentifié.

## Ce que Gmail exige depuis février 2024

Google a durci les règles. Depuis le 1er février 2024, tous les expéditeurs qui envoient des e-mails à des comptes Gmail doivent configurer l'authentification SPF **ou** DKIM sur leurs domaines d'envoi, disposer d'enregistrements DNS de transfert et inversés valides, envoyer en TLS, et ne pas usurper l'en-tête `De` d'une adresse Gmail.

Au-delà de 5 000 messages par jour, les exigences montent d'un cran : SPF **et** DKIM **et** un enregistrement DMARC, dont la règle d'application peut rester sur `none`.

Un artisan qui reçoit trente demandes par mois n'est pas concerné par le seuil des 5 000, mais par la première ligne. Et un message non authentifié n'est pas toujours rejeté : il est souvent classé en indésirable, sans que le client voie la moindre erreur.

## Trois enregistrements, trois rôles

SPF dit quelles machines ont le droit d'envoyer au nom du domaine. C'est une ligne `TXT` sur le domaine lui-même.

```
v=spf1 include:_spf.fournisseur.example ~all
```

Deux erreurs classiques : plusieurs enregistrements `TXT` avec `v=spf1` sur le même domaine, ce qui est invalide, et une liste d'`include` trop longue. On vérifie avec `dig` :

```bash
dig +short example.fr TXT | grep spf
```

DKIM signe les messages avec une clé privée et publie la clé publique dans le DNS du domaine : le destinataire peut vérifier que le message n'a pas été modifié en route. Sur un hébergement mutualisé, c'est souvent déjà configuré, à condition de l'activer.

DMARC dit quoi faire quand SPF et DKIM échouent, et il impose un alignement entre le domaine visible dans l'en-tête `De` et le domaine authentifié : c'est ce qui empêche l'usurpation.

```bash
dig +short _dmarc.example.fr TXT
```

Sur un des domaines que je gère, les deux commandes ont renvoyé une réponse vide. Aucun SPF, aucun DMARC. Ce n'est pas une catastrophe tant que le domaine n'envoie pas de courrier — mais dès qu'un formulaire de contact envoie via ce domaine, il faut les deux.

## Pourquoi le formulaire ment

Une fonction `mail()` qui échoue renvoie faux, et beaucoup de scripts ne regardent jamais la valeur de retour. D'autres utilisent un service SMTP, attrapent l'exception, et affichent quand même la page de remerciement.

Deux corrections, dans cet ordre. D'abord, stocker chaque message en base avant l'envoi : même si l'e-mail se perd, la demande de devis existe. Ensuite, journaliser le résultat réel de l'envoi — code SMTP, réponse du serveur — et ne jamais afficher « envoyé » sur une promesse non vérifiée.

Un formulaire qui échoue doit le dire, ou prévenir par un autre canal. Un artisan qui perd une demande par semaine ne s'en aperçoit pas ; il constate juste que « le site ne marche pas ».

## Cinq minutes de test

J'envoie un message depuis le formulaire vers une adresse Gmail que je contrôle, puis j'ouvre « Afficher l'original » et je lis les trois lignes d'authentification :

```
spf=pass smtp.mailfrom=example.fr
dkim=pass header.d=example.fr
dmarc=pass header.from=example.fr
```

Si l'une des trois est en `fail`, `none` ou `softfail`, le problème est identifié. Si les trois passent et que le message reste en indésirable, la cause est ailleurs : contenu, liens, réputation de l'IP d'envoi.

Ce test vaut mieux que n'importe quel service de notation de spam, parce qu'il montre exactement ce que Gmail a reçu.

## L'ordre de correction

1. Mettre SPF sur le domaine, avec un seul enregistrement, et vérifier que la machine qui envoie est bien incluse.
2. Activer DKIM chez l'hébergeur ou le fournisseur SMTP, puis vérifier que la clé est publiée.
3. Publier DMARC avec `p=none` d'abord, pour observer sans casser. Passer à `quarantine` seulement quand les rapports montrent que tout est aligné.
4. Envoyer depuis une adresse du domaine, jamais depuis une adresse `@gmail.com` en usurpant l'en-tête `De`.
5. Relancer le test, et refaire le test après chaque changement d'hébergeur.

Le point 5 est celui qu'on oublie. Un déménagement de site change souvent de serveur d'envoi, et l'`include` SPF de l'ancien hébergeur reste en place pendant que le nouveau n'est pas déclaré. Le formulaire fonctionne une semaine, puis les messages partent en indésirable sans que personne n'ait touché au formulaire.

## Ce que ça coûte quand on ne le fait pas

Rien, jusqu'au jour où un devis à 1 500 € ne reçoit pas de réponse parce que la demande n'est jamais arrivée. Le coût n'est pas technique, il est commercial, et il est invisible dans les statistiques du site puisque la page de remerciement s'affiche normalement.

C'est pour ça que je commence par là lors d'un audit : un site qui reçoit du trafic et n'envoie pas ses messages coûte plus cher qu'un site lent.

---

<!-- prêt à publier, NON publié -->

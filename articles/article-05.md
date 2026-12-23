---
title: "Le site est réussi, le domaine appartient à quelqu'un d'autre"
description: "Les règles ICANN qui permettent de récupérer un nom de domaine, les fenêtres de 60 jours qui bloquent un transfert, et la clause à mettre dans chaque devis."
tags: webdev,security,entrepreneur,devops
published: false
---

Un site se refait. Un nom de domaine, non. C'est la seule chose d'un projet web qui ne se remplace pas à l'identique : changez-le, et vous perdez les liens entrants, les favoris, les cartes de visite imprimées et les e-mails professionnels.

C'est aussi la seule chose qui reste souvent au nom de quelqu'un d'autre. L'ancien prestataire, un cousin qui « touchait à l'informatique », une agence qui facturait le forfait. Le site fonctionne, donc personne ne vérifie. Jusqu'au jour où il faut changer d'hébergeur, et où l'on découvre que le compte qui contrôle le domaine n'est pas accessible.

## Quatre informations à relever avant tout

```bash
whois example-artisan.fr | grep -iE "registrar:|expiry|status"
dig +short NS example-artisan.fr
```

Le registrar, la date d'expiration, les statuts, et les serveurs de noms. Depuis le RGPD, les données du titulaire sont souvent masquées dans le WHOIS public : la preuve de propriété se fait par un autre canal.

Ce que je cherche, c'est l'adresse e-mail de contact associée au domaine. C'est elle qui reçoit les demandes de transfert et les rappels d'expiration. Si cette adresse appartient à l'ancien prestataire, il contrôle la suite, même si le site est à vous.

Et si le domaine expire dans trois semaines, tout le reste attend. Un domaine arrivé à expiration peut être repris par quelqu'un d'autre : c'est le seul point du dossier où l'urgence est réelle.

## Les trois fenêtres de 60 jours

La politique de transfert entre registrars de l'ICANN prévoit des cas précis où un transfert peut être refusé. Trois concernent directement un client qui veut récupérer son domaine.

Le paragraphe 3.7.5 : une demande de transfert formulée dans les 60 jours suivant la création du domaine peut être refusée. Le 3.7.6 : idem dans les 60 jours suivant un transfert précédent. Et le 3.8.5 : après un changement de titulaire, le registrar peut poser un verrou de transfert de 60 jours, sauf si le titulaire a refusé ce verrou au moment du changement.

Un domaine récemment créé, transféré ou changé de titulaire ne bougera pas tout de suite, même avec les meilleures volontés. Le seul remède est le calendrier : on prépare, on attend, on transfère ensuite. Un transfert lancé en urgence un vendredi sur un domaine créé huit jours plus tôt échouera, et l'échec sera imputé à celui qui l'a demandé.

## Le code d'autorisation n'est pas une faveur

Pour transférer, il faut deux choses : que le verrou `clientTransferProhibited` soit levé, et qu'on vous remette le code d'autorisation du domaine.

La politique ICANN est explicite sur ce point. Le paragraphe 5.2 impose au registrar de fournir ce code au titulaire et de lever le verrou dans les cinq jours calendaires suivant la demande, s'il ne met pas à disposition un outil pour le faire soi-même. Le paragraphe 5.3 interdit de rendre cette procédure plus contraignante que celle utilisée pour modifier les contacts ou les serveurs de noms. Et le 5.4 précise qu'un registrar ne peut pas refuser de débloquer le domaine ou de délivrer le code au seul motif d'un litige de paiement avec le titulaire.

Traduction pratique : « le code est chez le service technique, on vous rappelle » n'est pas une réponse recevable au-delà de quelques jours. Encore faut-il être le titulaire au sens du registrar — d'où l'importance de l'adresse e-mail relevée plus haut.

## La procédure, dans l'ordre

1. Sauvegarder le site et la base avant de toucher au domaine. Le transfert ne déplace pas les fichiers.
2. Vérifier la date d'expiration et renouveler si nécessaire, idéalement plusieurs années.
3. Faire corriger les données du titulaire chez le registrar actuel : nom, adresse, e-mail du client.
4. Demander le déblocage et le code d'autorisation.
5. Lancer le transfert chez le nouveau registrar, avec le code, sans annuler l'ancien compte.
6. Attendre : le registrar actuel notifie le titulaire, qui peut s'opposer ; sans opposition, le transfert aboutit en quelques jours.
7. Vérifier les serveurs de noms après coup, puis seulement déplacer les fichiers et la base.

L'erreur classique est de faire les étapes 6 et 7 dans le désordre : changer les serveurs de noms avant que le transfert soit validé, ou déplacer les fichiers avant d'avoir vérifié que la zone DNS suit. On se retrouve avec un domaine chez un registrar, une zone chez un autre, et un site injoignable pendant vingt-quatre heures.

## Ce que ça change dans un devis

Une clause suffit, et elle protège les deux parties : « le nom de domaine est enregistré au nom du client, à l'adresse e-mail du client ; le client en reste propriétaire et administrateur ». Au moment de la livraison, on remet les accès, pas seulement le site.

Côté client, la question à poser est simple : « sur quel compte est le domaine, et à quelle adresse arrivent les renouvellements ? ». Si la réponse est « je ne sais pas », elle vaut un audit à elle seule.

Un site livré sans le domaine, c'est une maison dont on vous loue la clé. Le contenu est à vous, l'adresse ne l'est pas — et c'est l'adresse que les clients tapent.

---

<!-- prêt à publier, NON publié -->

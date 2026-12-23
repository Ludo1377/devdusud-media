---
title: "Le site d'un artisan tombe un vendredi soir : les huit premières heures"
description: "Diagnostiquer sans empirer les choses : distinguer DNS, serveur et application, sauvegarder avant de réparer, et ne changer le DNS que si c'est le DNS."
tags: devops,webdev,tutorial,security
published: false
---

Le scénario revient toujours au même moment : un vendredi soir, un artisan dont le site affiche une page blanche, un formulaire qui ne répond plus, et deux rendez-vous le lundi. Il ne sait pas qui héberge quoi, l'identifiant appartient à un ancien prestataire qui ne répond plus, et il veut savoir « si c'est grave ».

Trois couches empilées, une seule est cassée. Voici l'ordre dans lequel je les ouvre, et pourquoi je ne touche à rien avant la troisième étape.

## Constater depuis l'extérieur, avant tout

Tant que je n'ai pas vu le problème depuis une machine qui n'est pas la mienne, je ne sais rien. Deux commandes suffisent pour séparer le réseau du reste.

```bash
dig +short example-artisan.fr A
curl -sI https://example-artisan.fr/
```

Trois résultats, trois problèmes.

La résolution DNS ne renvoie rien, ou une adresse qui n'est plus la bonne : la zone est en cause, le serveur web n'a même pas été contacté.

`curl -I` renvoie `500`, `502` ou `503` : la connexion TCP et TLS se sont bien passées, c'est le serveur ou le code derrière qui a échoué.

`curl -I` renvoie `200` : le serveur va bien, et le visiteur voit quand même une page blanche. Le problème est dans le HTML, le thème, une redirection ou un script.

## Un 500 n'est pas une panne de DNS

La documentation MDN le dit sans détour : le code 500 signale que le serveur a rencontré une condition inattendue qui l'a empêché de traiter la requête, et c'est une réponse générique qui ne dit pas quelle erreur 5XX serait plus juste.

Autrement dit : `500` signifie « le code a planté », pas « l'adresse est fausse ». Si le DNS pointait ailleurs, vous recevriez une autre adresse IP ou une erreur de résolution, pas une page d'erreur servie par le serveur lui-même. Changer la zone DNS dans ce cas déplace la panne au lieu de la réparer, et en plus, vous ajoutez l'attente de propagation à votre temps de résolution.

Deux indices en dix secondes : l'en-tête `server` de la réponse, et le fait que l'erreur touche aussi une image statique ou seulement les pages PHP.

## Sauvegarder avant de réparer

Ensuite, et avant tout, je copie. Un fichier remplacé sans sauvegarde, c'est le point de non-retour.

```bash
tar czf site-$(date +%F).tar.gz ./public_html
mysqldump --single-transaction base > base-$(date +%F).sql
```

La taille compte autant que la commande. Une archive de 40 Ko pour un site qui faisait 300 Mo n'est pas une sauvegarde : il faut l'ouvrir, pas seulement la créer. `tar tzf` pour lister, et un `grep` dans le dump pour vérifier qu'une table connue est là. Huit minutes qui sauvent régulièrement la soirée.

## Réparer sur une copie, jamais en place

Le réflexe est de corriger en production parce que le client attend. C'est l'inverse : chaque essai est visible par les prospects, et un second fichier cassé s'ajoute au premier.

Je restaure la sauvegarde sur un sous-domaine de test ou en local, et je rejoue le scénario. Le cas typique : une mise à jour de thème incompatible avec la version de PHP du serveur. Sur la copie, on cherche ; en production, on applique une correction déjà vérifiée.

## Le DNS, seulement quand c'est vraiment le DNS

Si le diagnostic pointe la zone, alors oui, on y va — mais en sachant ce qu'on attend. Cloudflare documente que les enregistrements proxifiés ont un TTL `Auto` fixé à 300 secondes, non modifiable, et précise qu'il peut s'écouler plus de cinq minutes avant que vous constatiez vous-même le changement, à cause du cache local.

Une bascule DNS n'est donc pas instantanée, même bien faite. On ne la fait pas à 19 h un vendredi pour un rendez-vous le lundi, et jamais en même temps qu'une modification de code : après, on ne sait plus laquelle des deux a cassé quoi.

## Ce qui a réellement pris du temps

Pas la panne. Les accès. Le compte d'hébergement était au nom de l'ancien prestataire, le domaine aussi, et le client n'avait ni code de transfert, ni accès au panneau, ni accès à la boîte mail de contact.

La réparation technique a tenu en une heure. La remise en ordre des accès a tenu trois jours. C'est la vraie fragilité des sites que je croise : ils fonctionnent, et personne ne peut prouver qu'il possède quoi que ce soit.

## Ce que j'ai écrit au client pendant ce temps

Trois lignes, dans l'heure qui suit, puis à chaque étape : ce qui est constaté, ce qui est fait, ce qui reste, avec l'heure. Pas de « on est dessus », pas de délai inventé. Un artisan qui a deux rendez-vous lundi n'a pas besoin de vocabulaire technique, il a besoin de savoir s'il doit rappeler ses clients.

Si vous vérifiez votre propre site ce soir, faites les deux commandes du début : elles vous diront si le problème est le domaine, le serveur ou le code.

---

<!-- prêt à publier, NON publié -->

---
title: "Un 201 ne prouve pas une publication : lire l'état réel"
published: false
description: "Une API qui répond 201 a seulement reçu la requête. Trois vérifications de terrain pour distinguer l'accusé de réception de l'effet réel, du post en file au jeton rafraîchi."
tags: automation, webdev, testing, codequality
cover_image: https://cdn.stocksnap.io/img-thumbs/960w/JLRCGJRKYJ.jpg
---

## Le jour où l'API a dit oui et rien ne s'est passé

Un script envoie un post à une API d'ordonnancement. Réponse : 201 Created. Le script logge « publié », le tableau de bord de l'outil affiche le post, et pendant des heures personne ne regarde plus loin. Le post n'est pas publié. Il est en QUEUE : accepté, enregistré, jamais sorti.

Ce n'est pas un bug exotique. C'est la confusion la plus banale de l'automatisation : prendre l'accusé de réception pour l'effet. Un 201 dit « j'ai créé une ressource chez moi ». Il ne dit rien de ce que cette ressource deviendra. La publication est un état ultérieur, produit par un planificateur, un worker, un quota, une file. Tant que cet état n'a pas été lu, on ne sait rien.

Le coût de cette confusion est asymétrique : elle ne casse rien tout de suite, elle produit une fausse confiance, et la fausse confiance se paie plus tard, quand on croit avoir communiqué alors qu'on n'a rien envoyé.

## Ce que le code HTTP mesure vraiment

Un code de statut décrit la conversation entre le client et le serveur, pas le monde. 200 signifie « j'ai traité ta requête », 201 « j'ai créé une entité », 202 « je l'ai mise en file », 204 « c'est fait, rien à te dire ». Aucun de ces codes ne signifie « l'effet métier a eu lieu ». Cette nuance est facile à écrire dans une doc et difficile à tenir dans un script, parce que le chemin le plus court — envoyer, lire le code, logger — est aussi celui qui donne l'impression d'avoir fini.

La correction est mécanique : après l'appel, on lit l'état de la ressource à la source de vérité. Pas la réponse de l'API, pas le message du tableau de bord, mais la ligne en base avec son statut final. Un post n'est publié que lorsque la base dit PUBLISHED, et seulement à ce moment-là le script a le droit d'écrire « publié ». Tout le reste est une hypothèse déguisée en log.

Concrètement, cela veut dire deux choses dans le code. D'abord une fonction de vérification séparée de la fonction d'envoi : on envoie, on récupère l'identifiant, on relit plus tard. Ensuite une tolérance au délai : entre l'acceptation et la publication, il y a un intervalle légitime pendant lequel « pas encore publié » n'est pas une erreur. Le script doit distinguer trois états — accepté, publié, échoué — et jamais réduire le premier au deuxième.

## Le corollaire : les jetons qu'on rafraîchit

La même erreur se cache dans la gestion des jetons. Sur une intégration Bluesky, rafraîchir un jeton d'accès invalide l'ancien jeton de rafraîchissement. Si le nouveau n'est pas persisté, l'intégration casse au tour suivant : le jeton en base est désormais mort, et l'API répondra poliment qu'il est invalide. On croit à une panne réseau, on réessaie, on aggrave.

La règle est simple et non négociable : après un rafraîchissement, on réécrit les deux jetons — accès et rafraîchissement — dans la même transaction. Pas l'un puis l'autre dans deux requêtes séparées, pas « on verra plus tard » : les deux ensemble, ou rien. Une écriture partielle laisse la base dans un état où plus aucune valeur n'est valide, ce qui est strictement pire que de ne pas avoir rafraîchi du tout.

Ce point illustre la même leçon sous un autre angle : ce qui compte n'est pas ce que l'API a répondu pendant l'appel, c'est ce qui reste stocké après. La transaction est la seule frontière qui garantit que l'état persisté correspond à l'état voulu.

## Un compteur d'outil ne mesure que son outil

Troisième variante, plus insidieuse : croire un compteur sur la réalité qu'il ne mesure pas. Un outil affiche zéro activité, on en conclut que rien ne se passe. En réalité, l'outil ne compte que son propre canal. Le trafic, les publications ou les événements passent ailleurs, par un autre chemin qu'il n'instrumente pas.

Avant d'affirmer une inactivité, il faut donc identifier ce que le compteur observe réellement et le comparer à la source qui fait autorité pour la question posée. Un chiffre à zéro est une information sur l'instrument, pas sur le monde. Confondre les deux, c'est transformer une absence de mesure en conclusion positive — exactement le même péché que le 201 pris pour une publication.

Dans la pratique, cela se traduit par une question systématique : « quel système a le dernier mot sur ce fait ? » Pour une publication, c'est la base de l'outil de diffusion. Pour un accès, c'est le journal du serveur. Pour un paiement, c'est le prestataire. On lit celui-là, et on ne conclut qu'après.

## Ce que je vérifie désormais avant d'écrire « publié »

1. L'appel a renvoyé un identifiant, et cet identifiant est conservé.
2. La ressource est relue à la source de vérité, avec son statut final.
3. Le statut attendu est explicite : accepté n'est pas publié.
4. En cas d'échec, l'erreur est celle de la base ou de la file, pas une supposition sur le réseau.
5. Les jetons éventuels sont réécrits ensemble, dans une transaction.
6. Un compteur à zéro déclenche une question sur l'instrument avant toute conclusion.

Cette liste tient en une minute et évite des heures de fausse confiance. Le reste — la mise en forme, le ton, la fréquence — est secondaire face à cette seule question : qu'est-ce qui, dans le système, a le dernier mot sur le fait que je prétends constater ? Si la réponse n'est pas un état lu à la source, la conclusion n'existe pas encore.

Une dernière conséquence pratique : cette vérification doit être automatisée, pas mémorisée. Un script qui envoie doit aussi relire et comparer, sinon la discipline dépend de la vigilance de celui qui regarde les logs — et la vigilance, à trois heures du matin, n'est pas une garantie d'architecture.

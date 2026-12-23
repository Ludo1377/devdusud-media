---
title: "Une pile Docker qui ne démarre pas n'est pas en panne : compter les volumes d'abord"
published: false
description: "Volume présent mais dépendances absentes, docker run sans compose, volumes anonymes des images qui déclarent VOLUME, pont réseau qui ne joint pas 127.0.0.1 : quatre diagnostics mesurés."
tags: devops, linux, tools, architecture
cover_image: https://cdn.stocksnap.io/img-thumbs/960w/JLRCGJRKYJ.jpg
---

## Le scénario

Une pile Docker ne démarre pas. Les conteneurs sortent, ou l'un démarre et l'autre manque. On relance, on relance encore, et à chaque tour on obtient un état différent — ce qui donne l'illusion d'un problème instable, alors que c'est le signe d'un état d'installation incomplet.

Le diagnostic qui a marché cette semaine n'était pas « relancer plus fort ». C'était **compter**.

## Premier réflexe : compter les volumes attendus par le compose

Le fichier `docker-compose.yml` déclare un certain nombre de volumes nommés et de services. Sur le poste, un seul de ces volumes existait, et plusieurs dépendances manquaient. Cet état n'a qu'une lecture possible : le projet n'a jamais été déployé en entier. Ce n'est pas une panne de démarrage, c'est un déploiement partiel.

Concrètement, deux commandes donnent le verdict en quelques secondes :

```
docker compose config --volumes        # ce que la pile attend
docker volume ls | grep <nom-de-pile>  # ce qui existe réellement
```

Si les deux listes ne se recouvrent pas, aucune quantité de `docker compose up` ne produira un système cohérent. Il faut d'abord savoir ce qui manque, et pourquoi. Relancer une pile dont les dépendances ne sont pas là, c'est repeindre une façade sur un terrain vague.

## Deuxième piège : `docker run` sans compose ne laisse aucune trace

Un service lancé à la main par `docker run` fonctionne, puis disparaît. Il n'y a pas de fichier à relire, pas de configuration versionnée, pas de politique de redémarrage : au prochain redémarrage de la machine ou au premier plantage, le conteneur est parti et il ne reste qu'un volume orphelin. Trois services ont été perdus comme ça en octobre — pas perdus au sens de « en panne », perdus au sens de « personne ne sait plus comment les relancer, ni avec quels paramètres ».

La correction n'est pas technique, elle est structurelle : **un dossier par pile, un `docker-compose.yml` dedans**. Le compose est la seule mémoire fiable d'un service. On y ajoute une politique de redémarrage (`restart: unless-stopped`), une carte dans le Hub pour que le service soit visible de l'extérieur, et une ligne au registre. Puis un contrôle automatique — ici `verif-stacks-docker.py`, branché dans `sante-systeme.py` — pour que l'oubli soit détecté par une machine et pas par un humain distrait.

Un service qu'on ne peut pas relancer à partir d'un fichier n'est pas un service : c'est un processus en sursis.

## Troisième piège : l'image qui déclare `VOLUME` et fabrique des volumes anonymes

Postgres, Redis, MariaDB : ces images déclarent un `VOLUME` dans leur Dockerfile. La conséquence est mécanique et souvent ignorée : **chaque** conteneur lancé sans montage explicite crée un volume anonyme de plusieurs centaines de mégaoctets. On ne le voit pas dans `docker ps`, il n'a pas de nom lisible, et il survit à la suppression du conteneur. C'est une fuite silencieuse : le disque se remplit, et `docker volume ls` affiche une collection de hachages sans propriétaire.

Deux règles suffisent :

- en production, toujours un volume **nommé** monté explicitement dans le compose ;
- pour un test jetable, `--tmpfs` plutôt que le volume implicite, pour que rien ne survive.

Et une vérification : un contrôle qui liste les volumes non référencés par un compose est le seul moyen de voir la fuite avant que le disque ne la signale.

## Quatrième piège : le conteneur en réseau pont ne peut pas joindre `127.0.0.1`

Un conteneur lancé dans le réseau pont par défaut ne partage pas la boucle locale de l'hôte. Un service qui n'écoute que sur `127.0.0.1` de la machine est donc **injoignable** depuis le conteneur, et `host.docker.internal` ne change rien à l'affaire : ce nom résout vers une adresse de l'hôte, mais le service n'écoute pas sur cette adresse.

La solution qui garde le service local sans l'exposer :

```yaml
services:
  app:
    network_mode: host
    environment:
      - LISTEN_ADDRESS=127.0.0.1
```

`network_mode: host` donne au conteneur la pile réseau de l'hôte ; `LISTEN_ADDRESS=127.0.0.1` garantit que le service continue de n'écouter que sur la boucle locale — on a résolu l'accessibilité sans ouvrir le service au réseau. Puis on teste **depuis le conteneur**, pas depuis l'hôte, sinon on ne teste rien :

```
docker compose exec app wget -qO- http://127.0.0.1:PORT/health
```

Un test lancé depuis l'hôte valide la configuration de l'hôte. Seul le test lancé depuis le conteneur valide la connectivité du conteneur.

## La liste de contrôle qui reste

Ce qui a réellement évité les récidives, ce n'est pas l'intelligence du diagnostic — c'est la répétition d'une courte liste :

1. **Compter** les volumes et les services attendus avant de relancer quoi que ce soit.
2. **Vérifier les conflits de ports** avec les services natifs de la machine (`ss -ltnp`) avant d'attribuer un port à un conteneur.
3. **Un dossier, un compose**, `restart` explicite, jamais de `docker run` pour un service durable.
4. **Volume nommé** en production, `--tmpfs` pour les tests.
5. **Test depuis le conteneur** pour tout ce qui touche au réseau.
6. **Contrôle automatique** dans la santé du système, pour que l'orphelin soit vu avant de coûter une soirée.

## Ce que j'en retiens

Une pile Docker qui échoue raconte presque toujours une histoire d'installation incomplète ou de ressource implicite, pas une histoire de bug applicatif. Le réflexe utile n'est pas « relancer », c'est « compter ce qui devrait être là et regarder ce qui est là ». Deux commandes, un verdict, et on arrête de redémarrer au hasard : la différence entre déboguer et insister.

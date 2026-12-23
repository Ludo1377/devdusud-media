---
title: "Votre mot de passe a-t-il fuité ? Le test en 5 minutes, sans rien installer"
published: false
tags: security, beginners, tutorial, tools
---

![Votre mot de passe a-t-il fuité ? Illustration de l’article](https://raw.githubusercontent.com/Ludo1377/devdusud-media/main/mot-de-passe-fuite.png)

Vous utilisez le même mot de passe sur votre messagerie, votre banque et un site de recettes ? Vous n'êtes pas seul. Et c'est précisément le problème : quand un site se fait pirater, les mots de passe qu'il contenait circulent, et les pirates essaient ensuite la même combinaison ailleurs.

Bonne nouvelle : vérifier si votre adresse a été concernée prend cinq minutes, et ne demande aucun logiciel.

## Ce qu'on vérifie (et ce qu'on ne vérifie pas)

Il existe des bases de données publiques qui recensent les adresses mail trouvées dans des fuites connues. Le site de référence s'appelle **Have I Been Pwned** (haveibeenpwned.com). Vous y saisissez votre **adresse mail**, jamais votre mot de passe.

Règle d'or : ne tapez jamais votre mot de passe sur un site inconnu, même « pour vérifier ». Un faux site de vérification est une arnaque classique.

## Le parcours en 4 étapes

```mermaid
flowchart TD
    A[Saisir mon adresse mail sur haveibeenpwned.com] --> B{Une fuite trouvée ?}
    B -- Non --> C[Rien à faire, mais activer la double authentification]
    B -- Oui --> D[Lister les sites concernés]
    D --> E[Changer le mot de passe de chacun]
    E --> F[Activer la double authentification sur la messagerie]
```

1. **Ouvrez le site officiel** et saisissez votre adresse mail principale.
2. **Lisez le résultat.** Le site indique les fuites connues qui concernent cette adresse, avec la date et le type de données (mot de passe, numéro de téléphone, adresse…).
3. **Changez le mot de passe** de chaque service concerné. Pas seulement celui du site qui a fuité : tous ceux où vous utilisiez le même.
4. **Commencez par la messagerie.** C'est elle qui sert à réinitialiser tous les autres comptes. Si elle tombe, le reste suit.

## Un mot de passe qui tient

Un bon mot de passe est **long et unique**. Trois mots tirés au hasard et séparés par des tirets valent mieux qu'une phrase de dix caractères qu'on réutilise partout.

Pour ne pas tout retenir : un **gestionnaire de mots de passe** gratuit (il en existe plusieurs, libres ou intégrés à votre navigateur) génère et garde les mots de passe à votre place. Vous n'en retenez qu'un seul, très solide.

## La double authentification, la mesure la plus efficace

Même si votre mot de passe fuit, un second facteur bloque l'intrusion : un code envoyé sur votre téléphone, ou une application d'authentification. C'est le geste qui protège le plus pour un effort minime.

Attention au piège : **ne donnez jamais le code reçu à quelqu'un qui vous le demande**, même s'il prétend être le service client. Un code à usage unique ne sert qu'à vous connecter.

## Checklist à imprimer

- [ ] J'ai vérifié mes adresses mail sur un site officiel.
- [ ] J'ai changé les mots de passe des comptes concernés.
- [ ] Ma messagerie a un mot de passe unique et long.
- [ ] La double authentification est activée sur la messagerie.
- [ ] La double authentification est activée sur la banque.
- [ ] J'utilise un gestionnaire de mots de passe, ou je prévois de le faire cette semaine.

## Testez-vous

**Question 1.** Pour vérifier une fuite, vous devez saisir :
a) votre mot de passe actuel
b) votre adresse mail
c) votre numéro de carte bancaire

*Réponse : b. Jamais le mot de passe, jamais la carte.*

**Question 2.** Un message vous demande votre code de vérification « pour sécuriser votre compte ». Vous faites :
a) vous le donnez, c'est pour votre sécurité
b) vous ne le donnez à personne et vous passez par le site officiel

*Réponse : b.*

Vous avez une question sur un cas précis ? Écrivez-la en commentaire : les questions des lecteurs décident de la suite de cette série.

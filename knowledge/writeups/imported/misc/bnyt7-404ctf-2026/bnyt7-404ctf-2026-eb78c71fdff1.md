# Jean Quête

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F39564A42B434A0`
> Repository: Bnyt7/404CTF-2026
> Original path: Jean-Quete/README.md
> Source: https://github.com/Bnyt7/404CTF-2026/blob/1cfee077aecacbc17c2b20c90118ab9797e75705/Jean-Quete/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 404 CTF 2026
**Difficulty:** 

## Description

Sur Instagram, on recherche les followers de l'Institut du Cerveau et on cherche des "Jean". Normalement, un compte devrait attirer notre attention. En effet, on tombe sur un Jean quatrecentctf bien intéressant. Il n'y a pas grand-chose sur son compte, les images qu'il utilise sur ses posts sont des images libres de droit, mais ça va nous permettre de pivoter. https://www.instagram.com/jean_quatrecentctf/ Si on recherche "Jean Quatrecentctf", on tombe très rapidement sur son compte facebook. En regardant son profil, on sait que c'est un fan de restaurants. https://www.facebook.com/people/Jean-Quatrecentctf/61577353321253/ Il a fait un post où il mentionne son frère Il a également posté quelq

## Concept

Sur Instagram, on recherche les followers de l'Institut du Cerveau et on cherche des "Jean". Normalement, un compte devrait attirer notre attention. En effet, on tombe sur un Jean quatrecentctf bien intéressant. Il n'y a pas grand-chose sur son compte, les images qu'il utilise sur ses posts sont des images libres de droit, mais ça va nous permettre de pivoter. https://www.instagram.com/jean_quatrecentctf/ Si on recherche "Jean Quatrecentctf", on tombe très rapidement sur son compte facebook. En regardant son profil, on sait que c'est un fan de restaurants. https://www.facebook.com/people/Jean-Quatrecentctf/61577353321253/ Il a fait un post où il mentionne son frère Il a également posté quelq

## Objective

Reproduce the documented solution for Jean Quête and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Le début
- Les problèmes

## Phases

### analysis: Le début

Sur Instagram, on recherche les followers de l'Institut du Cerveau et on cherche des "Jean". Normalement, un compte devrait attirer notre attention. En effet, on tombe sur un Jean quatrecentctf bien intéressant. Il n'y a pas grand-chose sur son compte, les images qu'il utilise sur ses posts sont des images libres de droit, mais ça va nous permettre de pivoter. https://www.instagram.com/jean_quatrecentctf/ Si on recherche "Jean Quatrecentctf", on tombe très rapidement sur son compte facebook. En

**Expected:** Par contre je suis allé mangé à un restau avec mon frère récemment 😮
C'est à quarante bornes de là où il est (et presque 60 en voiture !) mais il a trouvé que ça valait le coup c'était si booooooooooon 
Oui j'ai un problème avec la nourriture et alors ?

### analysis: Les problèmes

Ma première idée était alors de chercher où ont été prises les photos de vacances. Même s'il a pris des vacances après le repas avec son frère, il aurait été possible de rebondir. Le chemin hypothétique aurait été le suivant : 1. Endroit localisé 2. Jean laisse un avis sur un restaurant aux alentours, on peut le retrouver sur google maps (16 mai environ) 3. A partir de son compte, on peut regarder s'il a posté d'autres avis, dont un vers le 28 mars qui mentionne son frère 4. Regarder toutes les

**Expected:** #ScanOne #graffiti #art #sainthilairederiez #france
From 🇸🇱 to 🇫🇷 #passion #colors #letterart #streetart #tags #spraycans @montanacans @montana_colors 🎨✨
scanonegraffiti.com
...
J'y ai mangé récemment avec mon frère, on s'est régalé ! Bien mieux que dans la gargotte à hamburgers juste à côté de son laboratoire :D

## Source

- Repository: `Bnyt7/404CTF-2026`
- Path: `Jean-Quete/README.md`
- Commit: `1cfee077aecacbc17c2b20c90118ab9797e75705`
- URL: https://github.com/Bnyt7/404CTF-2026/blob/1cfee077aecacbc17c2b20c90118ab9797e75705/Jean-Quete/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

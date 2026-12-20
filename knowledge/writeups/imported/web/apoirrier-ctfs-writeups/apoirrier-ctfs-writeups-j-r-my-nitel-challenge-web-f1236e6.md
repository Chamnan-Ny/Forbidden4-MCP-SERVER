# Jérémy Nitel - challenge web

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A8ACCB97F4A1FF3`
> Repository: apoirrier/CTFs-writeups
> Original path: BrigitteFriang/web.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/BrigitteFriang/web.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Le challenge web est introduit par Jérémy Nitel.

## Concept

Reproduce the documented solution for Jérémy Nitel - challenge web and recover the flag.

## Objective

Reproduce the documented solution for Jérémy Nitel - challenge web and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Récupérer le mail d'Evil Gouv
- Récupérer le mail d'Evil Gouv (command 2)
- Récupérer le mail d'Evil Gouv (command 3)
- Décrypter le PCAP

## Tools

wireshark, cyberchef

## Phases

### analysis: Récupérer le mail d'Evil Gouv

Rendons-nous sur le premier site (//4e9033c6eacf38dc2a5df7a14526bec1). Comme indiqué par Jérémy Nitel, le nom d'utilisateur et mot de passe sont assez peu originaux, et on se connecte avec admin/admin. Une fois connectés, on a accès à de nombreuses pages. On les visite toutes, et la page qui nous intéresse le plus est la page de gestion des stocks. En effet, en entrant une apostrophe dans la barre de recherche, on obtient une erreur SQL qu'on souhaite exploiter. On veut récupérer les données des

Documented artifact:
' AND 1=2 UNION SELECT table_schema, table_name, 3, 4, 5 FROM information_schema.tables UNION SELECT 1,2,3,4,'5

### analysis: Récupérer le mail d'Evil Gouv (command 2)

Rendons-nous sur le premier site (//4e9033c6eacf38dc2a5df7a14526bec1). Comme indiqué par Jérémy Nitel, le nom d'utilisateur et mot de passe sont assez peu originaux, et on se connecte avec admin/admin. Une fois connectés, on a accès à de nombreuses pages. On les visite toutes, et la page qui nous intéresse le plus est la page de gestion des stocks. En effet, en entrant une apostrophe dans la barre de recherche, on obtient une erreur SQL qu'on souhaite exploiter. On veut récupérer les données des

Documented artifact:
' AND 1=2 UNION SELECT table_name, column_name, 3, 4, 5 FROM information_schema.columns WHERE table_name='customer' UNION SELECT 1,2,3,4,'5

### analysis: Récupérer le mail d'Evil Gouv (command 3)

Rendons-nous sur le premier site (//4e9033c6eacf38dc2a5df7a14526bec1). Comme indiqué par Jérémy Nitel, le nom d'utilisateur et mot de passe sont assez peu originaux, et on se connecte avec admin/admin. Une fois connectés, on a accès à de nombreuses pages. On les visite toutes, et la page qui nous intéresse le plus est la page de gestion des stocks. En effet, en entrant une apostrophe dans la barre de recherche, on obtient une erreur SQL qu'on souhaite exploiter. On veut récupérer les données des

Documented artifact:
' AND 1=2 UNION SELECT id, name, email, delivery_address, signup_date FROM customer UNION SELECT 1,2,3,4,'5

### analysis: Décrypter le PCAP

La première partie finie, on obtient un fichier pcap qui est une capture réseau. On l'ouvre avec Wireshark et on observe une connexion chiffrée avec TLS 1.0. Les messages handshake sont également inclus. Ce sont eux qui permettent d'établir les secrets de connexion, donc si on arrive à les décrypter, on arrive à lire le contenu. On obtient en particulier le certificat du site web. Je casse le certificat et trouve sa clé privée avec rsactftool. J'ajoute la clé à ma liste de clés privées dans Wire

```bash
RsaCtfTool.py --publickey certificate --private
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `BrigitteFriang/web.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/BrigitteFriang/web.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

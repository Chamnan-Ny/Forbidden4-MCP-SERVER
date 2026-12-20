# Le braquage

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93F4C7902D893D27`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Web/Braquage.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Web/Braquage.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

On arrive sur une page où on doit entrer l'identifiant et le pseudo de la personne pour obtenir son téléphone, adresse et code. Malheureusement on ne connaît pas l'identifiant de TITI. Heureusement, le site est vulnérable à des injections SQL, ce qu'on apprend en entrant ' dans les champs: On apprend également que la page utilise MySQL. On peut donc tenter d'utiliser des payloads MySQL. On obtient la table complète en utilisant le payload: dans le champ identifiant. La requête complète devient probablement quelque chose du type SELECT * FROM table WHERE pseudo='' AND id = '' OR '1', ce qui est valide pour toutes les lignes. Téléphone :  Adresse :  Co

## Concept

Reproduce the documented solution for Le braquage and recover the flag.

## Objective

Reproduce the documented solution for Le braquage and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Discussions
- Informations
- Informations (command 2)
- Informations (command 3)

## Tools

sqlmap

## Phases

### analysis: Discussions

On arrive sur une page où on doit entrer l'identifiant et le pseudo de la personne pour obtenir son téléphone, adresse et code. Malheureusement on ne connaît pas l'identifiant de TITI. Heureusement, le site est vulnérable à des injections SQL, ce qu'on apprend en entrant ' dans les champs: On apprend également que la page utilise MySQL. On peut donc tenter d'utiliser des payloads MySQL. On obtient la table complète en utilisant le payload: dans le champ identifiant. La requête complète devient p

Documented artifact:
' OR '1' = '1

### analysis: Informations

Cette fois-ci il n'y a qu'un seul champ: On peut entrer le nom TITI, mais on n'obtient pas plus d'informations. Comme précédemment, on tente d'entrer un ' et on obtient une erreur MySQL. On peut donc tenter d'obtenir des données supplémentaires qui pourraient être dans le base de données. On suppose que la requête initiale est du type: On peut donc tenter de récupérer le nom de la table, en entrant le payload suivant: Le 1, permet d'avoir le bon nombre de colonnes (on sait qu'on en a deux), et l

Documented artifact:
SELECT id, cooperative FROM une_table WHERE id = '{id}'

### analysis: Informations (command 2)

Cette fois-ci il n'y a qu'un seul champ: On peut entrer le nom TITI, mais on n'obtient pas plus d'informations. Comme précédemment, on tente d'entrer un ' et on obtient une erreur MySQL. On peut donc tenter d'obtenir des données supplémentaires qui pourraient être dans le base de données. On suppose que la requête initiale est du type: On peut donc tenter de récupérer le nom de la table, en entrant le payload suivant: Le 1, permet d'avoir le bon nombre de colonnes (on sait qu'on en a deux), et l

Documented artifact:
TITI' UNION SELECT 1,table_name FROM information_schema.tables --

### analysis: Informations (command 3)

Cette fois-ci il n'y a qu'un seul champ: On peut entrer le nom TITI, mais on n'obtient pas plus d'informations. Comme précédemment, on tente d'entrer un ' et on obtient une erreur MySQL. On peut donc tenter d'obtenir des données supplémentaires qui pourraient être dans le base de données. On suppose que la requête initiale est du type: On peut donc tenter de récupérer le nom de la table, en entrant le payload suivant: Le 1, permet d'avoir le bon nombre de colonnes (on sait qu'on en a deux), et l

Documented artifact:
TITI' UNION SELECT 1,column_name FROM information_schema.columns WHERE table_name='Users

### analysis: Rencontres

Encore une page avec un seul champs, et qui utilise toujours MySQL. Rentrer le code d'opération trouvé précédemment nous donne immédiatement la date et l'heure de l'opération. Date :  Heure :  Tentons donc de voir s'il y a plus de tables ou de colonnes. En revanche cette fois-ci il y a des filtres: Il suffit de bypass les filtres un par un, comme il est indiqué quels caractères sont interdits. On remplace: espace par {} (et -- par # puisqu'il faut un espace ap

Documented artifact:
'/**/UNION/**/%53%45%4c%45%43%54/**/1,1,table_name/**/FROM/**/information_schema.tables/**/#

### analysis: Rencontres (command 2)

Encore une page avec un seul champs, et qui utilise toujours MySQL. Rentrer le code d'opération trouvé précédemment nous donne immédiatement la date et l'heure de l'opération. Date :  Heure :  Tentons donc de voir s'il y a plus de tables ou de colonnes. En revanche cette fois-ci il y a des filtres: Il suffit de bypass les filtres un par un, comme il est indiqué quels caractères sont interdits. On remplace: espace par {} (et -- par # puisqu'il faut un espace ap

Documented artifact:
'/**/UNION/**/%53%45%4c%45%43%54/**/1,1,column_name/**/FROM/**/information_schema.columns/**/WHERE/**/table_name='Password

### analysis: Rencontres (command 3)

Encore une page avec un seul champs, et qui utilise toujours MySQL. Rentrer le code d'opération trouvé précédemment nous donne immédiatement la date et l'heure de l'opération. Date :  Heure :  Tentons donc de voir s'il y a plus de tables ou de colonnes. En revanche cette fois-ci il y a des filtres: Il suffit de bypass les filtres un par un, comme il est indiqué quels caractères sont interdits. On remplace: espace par {} (et -- par # puisqu'il faut un espace ap

Documented artifact:
'/**/UNION/**/%53%45%4c%45%43%54/**/1,id,mdp/**/FROM/**/Password/**/WHERE/**/id='7456

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Web/Braquage.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Web/Braquage.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

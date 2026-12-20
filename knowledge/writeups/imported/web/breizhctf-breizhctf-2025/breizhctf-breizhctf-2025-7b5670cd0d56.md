# CurlMania

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8013A18FB5E51C1`
> Repository: BreizhCTF/breizhctf-2025
> Original path: web/curlmania/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/web/curlmania/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

La page principale énonce les règles nécessaires à suivre, la première règle est d'accéder à la page /1337. Si l'on se rend sur cette page, on obtient bien la validation de la première règle :

## Concept

La page principale énonce les règles nécessaires à suivre, la première règle est d'accéder à la page /1337. Si l'on se rend sur cette page, on obtient bien la validation de la première règle :

## Objective

Reproduce the documented solution for CurlMania and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Résolution

## Tools

burpsuite, curl

## Phases

### exploitation: Résolution

Afin de résoudre le challenge, il est possible de construire la requête curl suivante : Ou d'utiliser cette requête dans Burp : La seule difficulté résidait dans la longueur du content-type qui peut être gérée avec des espaces au niveau de la data en JSON.

```bash
curl --path-as-is -i -s -k -X $'GET' \
    -H $'Host: localhost:8002' -H $'User-Agent: J\'aime la galette saucisse' -H $'LIBEREZ-GCC: OUI' -H $'Content-Type: application/json' -H $'Referer: Je jure solennellement que mes intentions sont mauvaises mais je ne vais pas taper sur l\'infra' -H $'Content-Length: 1337' \
    -b $'jaiplustropdinspi=0' \
    --data-binary $'{\"enbretagne\":                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   \"il fait toujours beau\"}' \
    $'http://localhost:8002/1337?param1=35&param2=0&param3=0'
```

**Expected:** GET /1337?param1=35&param2=0&param3=0 HTTP/1.1
Host: localhost:8002
User-Agent: J'aime la galette saucisse
LIBEREZ-GCC: OUI
Cookie: jaiplustropdinspi=0;
Content-Type: application/json
Referer: Je jure solennellement que mes intentions sont mauvaises mais je ne vais pas taper sur l'infra
Content-Length: 1337

{"enbretagne":

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `web/curlmania/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/web/curlmania/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

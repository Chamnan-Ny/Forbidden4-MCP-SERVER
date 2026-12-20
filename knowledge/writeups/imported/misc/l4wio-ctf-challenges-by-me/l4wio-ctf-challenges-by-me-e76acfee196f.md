# XYZBANK

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5949AB7AA812EE45`
> Repository: l4wio/CTF-challenges-by-me
> Original path: 0x3004/200-XYZBANK/README.md
> Source: https://github.com/l4wio/CTF-challenges-by-me/blob/9513ec38a93b785b3ba765aff3d9b18023e83b1d/0x3004/200-XYZBANK/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Challenges By Me
**Difficulty:** 

## Description

The idea came from: http://www.phenoelit.org/blog/archives/2013/02/05/mysql_madness_and_rails/index.html So I've setup the challenge as the following: 1. Recieve credentials from cookie as JSON 2. Passed it into the query.

## Concept

The idea came from: http://www.phenoelit.org/blog/archives/2013/02/05/mysql_madness_and_rails/index.html So I've setup the challenge as the following: 1. Recieve credentials from cookie as JSON 2. Passed it into the query.

## Objective

Reproduce the documented solution for XYZBANK and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Bug
- Bug (command 2)

## Phases

### analysis: Bug

Briefly, Encoded JSON payload with password as 0 (integer). It come through login_query '%s' is been used, but... flaskext.mysql decided to treat it as real integer, doens't put 0 in a quote. The query will be like: Since pin column is INT type, so this type juggling trick doesn't affect on pin. But we can bruteforce it since, there are only 5 digits.

```bash
mysql> SELECT 123 FROM dual WHERE 1="somestring";
Empty set, 1 warning (0.00 sec)

mysql> SELECT 123 FROM dual WHERE 0="somestring";
+-----+
| 123 |
+-----+
| 123 |
+-----+
1 row in set, 1 warning (0.00 sec)
```

### analysis: Bug (command 2)

Briefly, Encoded JSON payload with password as 0 (integer). It come through login_query '%s' is been used, but... flaskext.mysql decided to treat it as real integer, doens't put 0 in a quote. The query will be like: Since pin column is INT type, so this type juggling trick doesn't affect on pin. But we can bruteforce it since, there are only 5 digits.

Documented artifact:
SELECT * FROM TABLE_USERS WHERE username='admin' AND password=0 AND pin='12345'

## Source

- Repository: `l4wio/CTF-challenges-by-me`
- Path: `0x3004/200-XYZBANK/README.md`
- Commit: `9513ec38a93b785b3ba765aff3d9b18023e83b1d`
- URL: https://github.com/l4wio/CTF-challenges-by-me/blob/9513ec38a93b785b3ba765aff3d9b18023e83b1d/0x3004/200-XYZBANK/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

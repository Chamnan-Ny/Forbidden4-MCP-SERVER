# SIFI - EPT Cinemas

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9D605461DE2598F8`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/web/EPT Cinemas/sifi/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/EPT%20Cinemas/sifi/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

When we first look at the app.py file in the handout, it seems like a lot of the SQL queries are properly using parameterization - as it should. However, one query sticks out on line 28: This query is executed from the route /book/, and seems to be vulnerable to SQL injection - one of the most classical errors in applications that interact with a database. The DMBS (database) seems to be SQLite:

## Concept

When we first look at the app.py file in the handout, it seems like a lot of the SQL queries are properly using parameterization - as it should. However, one query sticks out on line 28: This query is executed from the route /book/, and seems to be vulnerable to SQL injection - one of the most classical errors in applications that interact with a database. The DMBS (database) seems to be SQLite:

## Objective

Reproduce the documented solution for SIFI - EPT Cinemas and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon/initial assessment
- Exploitation

## Tools

sqlmap, python, file

## Phases

### recon: Recon/initial assessment

When we first look at the app.py file in the handout, it seems like a lot of the SQL queries are properly using parameterization - as it should. However, one query sticks out on line 28: This query is executed from the route /book/, and seems to be vulnerable to SQL injection - one of the most classical errors in applications that interact with a database. The DMBS (database) seems to be SQLite:

```python
movie = conn.execute("SELECT * FROM movies WHERE id = "+str(movie_id)).fetchone()
```

### exploitation: Exploitation

sqlmap can be used to exploit the SQL injection vulnerability: The command above tries to exploit the vulnerability and dump all tables: We can then find that the table flag contains the flag. The flag is: <REDACTED_FLAG>

```bash
sqlmap -u "https://sifi-e4c9cd0c-cinema.ept.gg/book/1" --dbms=sqlite --dump-all
```

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/web/EPT Cinemas/sifi/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/EPT%20Cinemas/sifi/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

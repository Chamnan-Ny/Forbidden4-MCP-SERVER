# Amongst Ourselves: Shipmate - Provide Credentials

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3954F846D242EB5A`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/plaid-ctf-2022/amongst-ourselves-shipmate/web.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/plaid-ctf-2022/amongst-ourselves-shipmate/web.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2022
**Difficulty:** 

## Description

Green starts teleporting wildly around The Shelld before suddenly disappearing. Meanwhile, Brown inspects the access logs on the ship's computer to piece together a timeline of the murders.

## Concept

Green starts teleporting wildly around The Shelld before suddenly disappearing. Meanwhile, Brown inspects the access logs on the ship's computer to piece together a timeline of the murders.

## Objective

Reproduce the documented solution for Amongst Ourselves: Shipmate - Provide Credentials and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

The flag is in the database. In packages/game-server/src/systems/ProvideCredentialsSystem.ts, there are some filters to prevent SQL Injection. The server is using PostgreSQL. First, it replaces a single quote with two single quotes. We can give it two single quotes, and it will only replace the first one. The consecutive three single quotes will be treated as a single quote, and the previous part till the single quote is the content of the string. Then, we can use union select 1,*from flag-- to

Documented artifact:
// No sql injection
username = username.replace("'", "''");
password = <REDACTED_SECRET>"'", "''");

// Max length of username and password is 32
username = username.substring(0, 32);
password = <REDACTED_SECRET>, 32);

pool.query(
    `SELECT id, username FROM users WHERE username = '${username}' AND password = <REDACTED_SECRET>'`
)
    .then((result) => {
        ...
        if (result.rows[0].id !== this.credentials.id) {
            throw new Error("Invalid credentials");
        }

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/plaid-ctf-2022/amongst-ourselves-shipmate/web.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/plaid-ctf-2022/amongst-ourselves-shipmate/web.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

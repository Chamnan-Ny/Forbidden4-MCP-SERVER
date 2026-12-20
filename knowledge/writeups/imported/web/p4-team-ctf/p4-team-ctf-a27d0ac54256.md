# web 70

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB9A1691AA792FAE`
> Repository: p4-team/ctf
> Original path: 2016-02-20-internetwache/web_70/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/web_70/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2016 02 20 Internetwache
**Difficulty:** 

## Description

Description: We all love secrets. Without them, our lives would be dull. A student wrote a secure secret store, however he was babbling about problems with the database. Maybe I shouldn't use the 'admin' account. Hint1: Account deletion is intentional. Hint2: I can't handle long usernames. ENG PL In the task we get access to www page which allows us to register a user and set a "secret" value for him. We expected that we were supposed to login as admin and the secret for the admin would be the flag. We spent a lot of time on this, trying a lot of stuff including XSS (the page was vulnerable), blind SQLi and many more. We have noticed that it was possible to change password for our users if w

## Concept

Description: We all love secrets. Without them, our lives would be dull. A student wrote a secure secret store, however he was babbling about problems with the database. Maybe I shouldn't use the 'admin' account. Hint1: Account deletion is intentional. Hint2: I can't handle long usernames. ENG PL In the task we get access to www page which allows us to register a user and set a "secret" value for him. We expected that we were supposed to login as admin and the secret for the admin would be the flag. We spent a lot of time on this, trying a lot of stuff including XSS (the page was vulnerable), blind SQLi and many more. We have noticed that it was possible to change password for our users if w

## Objective

Reproduce the documented solution for web 70 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Secret Store (Web, 70p)
- The Secret Store (Web, 70p) (command 2)

## Tools

python

## Phases

### analysis: The Secret Store (Web, 70p)

Description: We all love secrets. Without them, our lives would be dull. A student wrote a secure secret store, however he was babbling about problems with the database. Maybe I shouldn't use the 'admin' account. Hint1: Account deletion is intentional. Hint2: I can't handle long usernames. ENG PL In the task we get access to www page which allows us to register a user and set a "secret" value for him. We expected that we were supposed to login as admin and the secret for the admin would be the f

```python
payload = 'admin'+(' '*27)+'aa'
```

### analysis: The Secret Store (Web, 70p) (command 2)

Description: We all love secrets. Without them, our lives would be dull. A student wrote a secure secret store, however he was babbling about problems with the database. Maybe I shouldn't use the 'admin' account. Hint1: Account deletion is intentional. Hint2: I can't handle long usernames. ENG PL In the task we get access to www page which allows us to register a user and set a "secret" value for him. We expected that we were supposed to login as admin and the secret for the admin would be the f

```python
payload = 'admin'+(' '*27)+'aa'
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-20-internetwache/web_70/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/web_70/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

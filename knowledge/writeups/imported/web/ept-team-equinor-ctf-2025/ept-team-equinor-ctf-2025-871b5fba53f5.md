# LOUD CRM' writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-76C44A04E9266A9C`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/web/LOUD CRM/Norske Nøkkelsnikere/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/LOUD%20CRM/Norske%20Nøkkelsnikere/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

I started by downloading the provided source code handout. I quickly looked through the code, and noticed authentication did some strange things with capitalisation of usernames. Specifically I noticed the following code during the registration process: The code checks if the inputted username is the same after being converted to uppercase (effectively if the username is in uppercase), and if there is already a user with that username. That means that we can register a "taken" username by not using full uppercase letters. This works because when registering, the username is turned into uppercase.

## Concept

I started by downloading the provided source code handout. I quickly looked through the code, and noticed authentication did some strange things with capitalisation of usernames. Specifically I noticed the following code during the registration process: The code checks if the inputted username is the same after being converted to uppercase (effectively if the username is in uppercase), and if there is already a user with that username. That means that we can register a "taken" username by not using full uppercase letters. This works because when registering, the username is turned into uppercase.

## Objective

Reproduce the documented solution for LOUD CRM' writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Source code analysis
- Source code analysis (command 2)

## Tools

python

## Phases

### exploitation: Source code analysis

I started by downloading the provided source code handout. I quickly looked through the code, and noticed authentication did some strange things with capitalisation of usernames. Specifically I noticed the following code during the registration process: The code checks if the inputted username is the same after being converted to uppercase (effectively if the username is in uppercase), and if there is already a user with that username. That means that we can register a "taken" username by not us

```python
if username == username.upper() and auth.user_exists_upper(username):
  flash("That handle already exists. Choose a different one.")
  return render_template("register.html", form=request.form)
```

### exploitation: Source code analysis (command 2)

I started by downloading the provided source code handout. I quickly looked through the code, and noticed authentication did some strange things with capitalisation of usernames. Specifically I noticed the following code during the registration process: The code checks if the inputted username is the same after being converted to uppercase (effectively if the username is in uppercase), and if there is already a user with that username. That means that we can register a "taken" username by not us

```python
def register_user(...) -> UserRecord:
    username_upper = username.upper()
```

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/web/LOUD CRM/Norske Nøkkelsnikere/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/LOUD%20CRM/Norske%20Nøkkelsnikere/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

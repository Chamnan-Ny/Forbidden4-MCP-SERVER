# Loud CRM - EquinorCTF 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0B3C4DE2A69F548`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/web/LOUD CRM/synapse_burnout/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/LOUD%20CRM/synapse_burnout/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Our new CRM platform SHOUTS EVERYTHING because the developer thought it would "improve readability." Now every time I log in, it feels like someone is SCREAMING IN MY HEAD. Alice from accounting has the flag. Maybe you can make the system stop yelling long enough to get in?

## Concept

By the challenge description, we know we are supposed to gain access to Alice's account First I start by registering a user, and notice that in the payload sent in the POST to /register my username was automatically capitalized: I start by inspecting the /register endpoint: @app.route("/register", methods=["GET", "POST"]) def register(): if request.method == "POST": username = request.form.get("username", "").strip() display_name = request.form.get("display_name", "").strip() password = <REDACTED_SECRET>"password", "") if not username or not display_name or not password: <REDACTED_SECRET>"Complete every field before continuing.") return render_template("register.html", form=request.form) if username ==

## Objective

Reproduce the documented solution for Loud CRM - EquinorCTF 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Analysis ---- (command 2)
- Analysis ---- (command 3)

## Tools

burpsuite, python

## Phases

### analysis: ---- Analysis ----

By the challenge description, we know we are supposed to gain access to Alice's account First I start by registering a user, and notice that in the payload sent in the POST to /register my username was automatically capitalized: I start by inspecting the /register endpoint: @app.route("/register", methods=["GET", "POST"]) def register(): if request.method == "POST": username = request.form.get("username", "").strip() display_name = request.form.get("display_name", "").strip() password = <REDACTED_SECRET>

Documented artifact:
username=VARANDA&display_name=varanda&password=pass

**Expected:** return render_template("register.

### analysis: ---- Analysis ---- (command 2)

By the challenge description, we know we are supposed to gain access to Alice's account First I start by registering a user, and notice that in the payload sent in the POST to /register my username was automatically capitalized: I start by inspecting the /register endpoint: @app.route("/register", methods=["GET", "POST"]) def register(): if request.method == "POST": username = request.form.get("username", "").strip() display_name = request.form.get("display_name", "").strip() password = <REDACTED_SECRET>

Documented artifact:
- I see the issue right away! When I create a user, in order to see if that username already exists, the server checks if the **provided username is equal to it's capitalized version**. If I **provide a lower case username**, the username will be considered unique. We can use this to create an account as if with the username Alice, and get our flag!

### ---- Exploitation ----

- I change the username to lowercase in Burp:

**Expected:** return render_template("register.

### analysis: ---- Analysis ---- (command 3)

By the challenge description, we know we are supposed to gain access to Alice's account First I start by registering a user, and notice that in the payload sent in the POST to /register my username was automatically capitalized: I start by inspecting the /register endpoint: @app.route("/register", methods=["GET", "POST"]) def register(): if request.method == "POST": username = request.form.get("username", "").strip() display_name = request.form.get("display_name", "").strip() password = <REDACTED_SECRET>

Documented artifact:
- Our user is successfully created!
- Then we just need to login with the credentials `alice:pass` and we get the flag!

- **Flag: <REDACTED_FLAG>**

team: *synapse_burnout*
writeup by *varanda* - 10/11/2025

**Expected:** return render_template("register.

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/web/LOUD CRM/synapse_burnout/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/LOUD%20CRM/synapse_burnout/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

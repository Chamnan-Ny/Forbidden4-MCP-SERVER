# lost-pyramid

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-829D09FF69071CC0`
> Repository: CUCTF/ctf-writeups
> Original path: csaw-2024/web/lost-pyramid/lostpyramid-writeup.md
> Source: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/csaw-2024/web/lost-pyramid/lostpyramid-writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** CSAW 2024
**Difficulty:** 

## Description

Lost Pyramid is an interactive web site that lets users navigate through various rooms in a Pyramid in a point-and-click style. One of the rooms, the "King's lair", is not accessible, returning the error "Access Denied: King said he does not way to see you today." The source code of the web server is given, telling us that the website is powered by flask using jinja2 templates. We can also see that JSON Web Tokens (JWTs) are used to authenticate visitors. Specifically, every time a user visits the /entrace page (which every user is redirected to upon navigating to the / endpoint), a JWT cookie is set containing the following payload: The flag is rendered as part of the inaccessible /kings_la

## Concept

One major vulnerability of this web server implementation is found on the /scarab_room endpoint. This endpoint features a page that lets the user input a name, and then renders it as part of the response page. The issue is that instead of using jinja2 to safely place the string into the page, string concatenation is used. Additionally, all global variables are passed into the render_template_string function: ''' + name + ''' ''', name=name, globals()) token = <REDACTED_SECRET>, key, algorithm="HS256") token 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJST0xFIjoicm95YWx0eSIsIkNVUlJFTlRfREFURSI6IktJTkdTREFZIiwiZXhwIjo5NjM0OTk3MDUxMH0.E9nWIU_ciMqIQNXYmo1dUGMNLgrgJnLvukRt4mEtAWk'

## Objective

Reproduce the documented solution for lost-pyramid and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Context
- Vulnerability
- Vulnerability (command 2)
- Vulnerability (command 3)

## Phases

### analysis: Context

Lost Pyramid is an interactive web site that lets users navigate through various rooms in a Pyramid in a point-and-click style. One of the rooms, the "King's lair", is not accessible, returning the error "Access Denied: King said he does not way to see you today." The source code of the web server is given, telling us that the website is powered by flask using jinja2 templates. We can also see that JSON Web Tokens (JWTs) are used to authenticate visitors. Specifically, every time a user visits t

Documented artifact:
{
	"ROLE": "commoner",
	"CURRENT_DATE": (current date in D_M_YY_AD format),
	"exp": (date 3000 years from now)
}

**Expected:** returning the error "Access Denied: King said he does not way to see you today.

### analysis: Vulnerability

One major vulnerability of this web server implementation is found on the /scarab_room endpoint. This endpoint features a page that lets the user input a name, and then renders it as part of the response page. The issue is that instead of using jinja2 to safely place the string into the page, string concatenation is used. Additionally, all global variables are passed into the render_template_string function: ''' + name + ''' ''', name=name, globals()) token = <REDACTED_SECRET>, key, algorithm="

Documented artifact:
This means that we can actually inject a jinja2 expansion into the page, by inputting it into the name field. Unfortunately, we can't just dump the flag directly using this method, as some primitive validation is performed on the `name` variable. Only alphanumeric characters, curly braces, and a selection of hieroglyphs are allowed. In other words, we can dump only global variables that contain exclusively alphanumeric characters, with the curly braces letting us write out the jinja expansion syntax: `{{VARNAME}}`. This lets us retrieve the `PUBLICKEY` and `KINGSDAY` variables, but not `PRIVATE_KEY` since it contains an underscore.

Since JWTs are stored in cookies on the client-side, a cryptographic signature is added to them to ensure the server is the one that set them. This signature is then verified by the server when the JWT is read. JWTs support multiple encryption algorithms, both symmetric and asymmetric. This server uses an asymmetric EdDSA keypair, mean

### analysis: Vulnerability (command 2)

One major vulnerability of this web server implementation is found on the /scarab_room endpoint. This endpoint features a page that lets the user input a name, and then renders it as part of the response page. The issue is that instead of using jinja2 to safely place the string into the page, string concatenation is used. Additionally, all global variables are passed into the render_template_string function: ''' + name + ''' ''', name=name, globals()) token = <REDACTED_SECRET>, key, algorithm="

Documented artifact:
This means that the server will accept a JWT encrypted using a symmetric algorithm like HS256, and verify it using the public key. The reason this is an issue is that we can retrieve the public key, and since the algorithm is symmetric, the verification will pass if the token is signed using that same public key, giving an attacker the ability to craft and sign arbitrary JWTs.

## Exploit

To obtain the flag, we begin by leaking the `PUBLICKEY` and `KINGSDAY` variables by navigating to `/scarab_room` and setting our name to `{{PUBLICKEY}}` then `{{KINGSDAY}}`.
We can then use the PyJWT library to craft our custom JWT, setting the role to `royalty`, the date to the value of the `KINGSDAY` variable we leaked, and using the public key with the `HS256` algorithm:

### analysis: Vulnerability (command 3)

One major vulnerability of this web server implementation is found on the /scarab_room endpoint. This endpoint features a page that lets the user input a name, and then renders it as part of the response page. The issue is that instead of using jinja2 to safely place the string into the page, string concatenation is used. Additionally, all global variables are passed into the render_template_string function: ''' + name + ''' ''', name=name, globals()) token = <REDACTED_SECRET>, key, algorithm="

Documented artifact:
All we now need to do is replace the JWT in the browser's dev tools with the new value, and navigate to `/kings_lair`, which tells us the flag.

## Remediation

The first step in securing this web site is changing the `/scarab_room` endpoint to actually use jinja properly. Instead of concatenating the name with the HTML, it should be set as `{{ name }}` directly in the HTML string. Additionally, `**globals` should not be passed into the render function, as every expanded variable should be pasted in manually for better security.

The next step is to change the verification code to only accept EdDSA-signed tokens, by replacing `get_default_algorithms()` with `['EdDSA']`.

## Source

- Repository: `CUCTF/ctf-writeups`
- Path: `csaw-2024/web/lost-pyramid/lostpyramid-writeup.md`
- Commit: `735ab9bae56924b6ef14323a8f57b96076d0c19c`
- URL: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/csaw-2024/web/lost-pyramid/lostpyramid-writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

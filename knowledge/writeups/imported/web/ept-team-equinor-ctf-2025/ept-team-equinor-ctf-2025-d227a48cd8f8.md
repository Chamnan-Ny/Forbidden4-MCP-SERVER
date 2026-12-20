# Breadcrumbs - EquinorCTF 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F295BBA5187F91B3`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/web/breadcrumbs/synapse_burnout/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/breadcrumbs/synapse_burnout/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Follow the breadcrumbs to find the flag! Site: *https://breadcrumbs.ept.gg*

## Concept

We are presented with a page that has a keyboard. I instinctively start typing the flag format. However, when I press a key that isn't correct, the letters dissapear and I have to start again. The web app sends a GET to /E when I press 'E' to /P when I press 'P', etc. I immediately start thinking about how the server is keeping track of where I am in the flag, so I decide to take a look at the cookies when I have EPT{ typed in: session=eyJmaWR4Ijo0LCJzZXNzaW9uX2lkIjoiYmQ2YzhkOTAtNGI4My00MTZjLWFjYWMtMTc5NTk0YzQzZTY3In0.aRIchA.g-VeUaUvl7uJTH0Q-ePc88zZh8g This looks like a JWT, so i put it into a decoder: It's a JWT with a weird payload. But the fidx header contains the number 4! At this point

## Objective

Reproduce the documented solution for Breadcrumbs - EquinorCTF 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation ----- (command 2)

## Tools

python

## Phases

### exploitation: ---- Exploitation -----

After all this is a competition with limited time, so I decided to use my friend Copilot to help me write this script: I'm playing a CTF and I need you to write me a multithreaded bruteforce script. I need you to bruteforce the https://breadcrumbs.ept.gg/* endpoint (GET) using the characters in the image I sent. The session cookie is a JWT that contains the field 'fidx' in its header. fidx represents the current char. If the attempt succeeds, the current_fidx will be incremented. Else, it will g

Documented artifact:
- I left the script running and left the room to go eat some dinner:

- When I got back, **BOOM!** Nothing better than a full belly and a flag!

**Expected:** - After changing a bit the script it spat out, i ended with this:

### exploitation: ---- Exploitation ----- (command 2)

After all this is a competition with limited time, so I decided to use my friend Copilot to help me write this script: I'm playing a CTF and I need you to write me a multithreaded bruteforce script. I need you to bruteforce the https://breadcrumbs.ept.gg/* endpoint (GET) using the characters in the image I sent. The session cookie is a JWT that contains the field 'fidx' in its header. fidx represents the current char. If the attempt succeeds, the current_fidx will be incremented. Else, it will g

Documented artifact:
- **Flag: <REDACTED_FLAG>**

team: *synapse_burnout*
writeup by *varanda* - 10/11/2025

**Expected:** - After changing a bit the script it spat out, i ended with this:

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/web/breadcrumbs/synapse_burnout/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/breadcrumbs/synapse_burnout/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

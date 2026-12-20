# Of CORS I can help! - EquinorCTF 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4C127097CAADF891`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/web/Of CORS I Can Help!/synapse_burnout/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/Of%20CORS%20I%20Can%20Help!/synapse_burnout/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Jenny is the corporate concierge who fetches intranet pages so employees don’t have to click around. She’ll happily visit whatever link the portal hands her while staying logged in as staff. Take her for a spin and see if that generosity extends to the flag.

## Concept

In this challenge, we see a website that allows us to introduce a URL for the company's internal chatbot to summarize. However, the page must belong to the company. Looking at the source code, I immediately notice 2 interesting endpoints: @app.get("/goto") async def redirect(url: str) -> RedirectResponse: return RedirectResponse(url) async def get_flag(request: Request) -> JSONResponse: if request.cookies.get("session") == STAFF_COOKIE_VALUE: flag_value = os.getenv("FLAG", FLAG_DEFAULT) return JSONResponse({"flag": flag_value}) return JSONResponse(status_code=403, content={"error": "forbidden"}) fetch('https://synapseburnout-305937a7-ofcors.ept.gg/flag', { credentials: 'include', mode: 'cors

## Objective

Reproduce the documented solution for Of CORS I can help! - EquinorCTF 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Analysis ----- (command 2)
- Analysis ----- (command 3)

## Tools

python

## Phases

### analysis: ---- Analysis -----

In this challenge, we see a website that allows us to introduce a URL for the company's internal chatbot to summarize. However, the page must belong to the company. Looking at the source code, I immediately notice 2 interesting endpoints: @app.get("/goto") async def redirect(url: str) -> RedirectResponse: return RedirectResponse(url) async def get_flag(request: Request) -> JSONResponse: if request.cookies.get("session") == STAFF_COOKIE_VALUE: flag_value = os.getenv("FLAG", FLAG_DEFAULT) return J

**Expected:** we see a website that allows us to introduce a URL for the company's internal chatbot to summarize.

### analysis: ---- Analysis ----- (command 2)

In this challenge, we see a website that allows us to introduce a URL for the company's internal chatbot to summarize. However, the page must belong to the company. Looking at the source code, I immediately notice 2 interesting endpoints: @app.get("/goto") async def redirect(url: str) -> RedirectResponse: return RedirectResponse(url) async def get_flag(request: Request) -> JSONResponse: if request.cookies.get("session") == STAFF_COOKIE_VALUE: flag_value = os.getenv("FLAG", FLAG_DEFAULT) return J

Documented artifact:
- Based on the challenge name, I assumed we are supposed to perform a **CORS (Cross-Origin Resource Sharing)** attack.

- We can bypass the company URL restriction by using the available **/goto** endpoint and passing **our exploit in the url parameter**. Let's test it out:

- It works! We can get the bot to visit a non-company website!

### ---- Exploitation -----

- Now we need to host the malicious script that will get the bot to visit /flag while keeping his cookies:

**Expected:** we see a website that allows us to introduce a URL for the company's internal chatbot to summarize.

### analysis: ---- Analysis ----- (command 3)

In this challenge, we see a website that allows us to introduce a URL for the company's internal chatbot to summarize. However, the page must belong to the company. Looking at the source code, I immediately notice 2 interesting endpoints: @app.get("/goto") async def redirect(url: str) -> RedirectResponse: return RedirectResponse(url) async def get_flag(request: Request) -> JSONResponse: if request.cookies.get("session") == STAFF_COOKIE_VALUE: flag_value = os.getenv("FLAG", FLAG_DEFAULT) return J

Documented artifact:
- Let's try it:

- **Flag: <REDACTED_FLAG>**

team: *synapse_burnout*
writeup by *varanda* - 09/11/2025

**Expected:** we see a website that allows us to introduce a URL for the company's internal chatbot to summarize.

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/web/Of CORS I Can Help!/synapse_burnout/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/Of%20CORS%20I%20Can%20Help!/synapse_burnout/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

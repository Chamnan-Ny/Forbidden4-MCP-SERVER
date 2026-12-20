# Aegis Ops Console — HackCTF Web Challenge Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F259D12122D5B525`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Aegis_Ops_Console_Writeup.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Aegis_Ops_Console_Writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Target: http://{target_ip}:5000 Category: Web Vulnerabilities: 1. JWT algorithm confusion (RS256 → HS256) using the published public key as an HMAC secret 2. Server-Side Request Forgery (SSRF) with a weak string-based loopback denylist Flag:  Status: Solved Date: 2026-10-25

## Concept

Reproduce the documented solution for Aegis Ops Console — HackCTF Web Challenge Write-up and recover the flag.

## Objective

Reproduce the documented solution for Aegis Ops Console — HackCTF Web Challenge Write-up and recover the flag.

## Prerequisites

- The VPN connection was already established. No source code was available, so the assessment was black-box.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 5/5 snippets parsed; none executed.

## Indicators

- 1. Executive Summary
- 2. Challenge Brief and Hints
- 4. Phase 0 — Connectivity Check
- 5.1 Enumerating the documented entry points

## Tools

curl, python, strings, file

## Phases

### analysis: 1. Executive Summary

Aegis Ops Console is an internal operations dashboard. The landing page advertises a demo analyst account (analyst / analyst), documents a small JSON API, and publishes the token-signing public key at /pubkey.pem. The application uses RS256 JWTs for authentication. The verifier, however, trusts the alg field inside the token instead of pinning RS256. By changing the token algorithm to HS256 and signing the token with the publicly available PEM public key, it was possible to forge an admin token.

Documented artifact:
published public key
        ↓
JWT algorithm confusion (RS256 → HS256)
        ↓
forged admin token
        ↓
admin-only /console/fetch SSRF
        ↓
alternate loopback encoding bypasses denylist
        ↓
http://127.0.0.1:5000/internal/flag
        ↓

**Expected:** returned the flag from the loopback-only /internal/flag endpoint.

### analysis: 2. Challenge Brief and Hints

The challenge description contained several deliberate hints: Aegis Ops Console is an internal operations dashboard. Analysts get a read-only view; the good stuff is admin-only, and the token-signing public key is published for "integration partners." Become admin, then use the admin diagnostics to reach something you shouldn't. Mapping the hints to the likely attack path: The landing page then removed most of the guesswork by publishing an explicit API reference: It also provided the demo crede

**Expected:** POST /login              issue a session token
GET  /console            claims + operator briefing
GET  /console/fetch      server-side fetch (admin)
GET  /pubkey.pem         token signing public key
GET  /internal/flag      loopback only
...
analyst / analyst

### analysis: 4. Phase 0 — Connectivity Check

The first request was a simple connectivity and fingerprint check: Response: The response was a custom dark-themed dashboard page titled Aegis Ops Console · HackCTF. The server header confirmed gunicorn. The page advertised the demo account and the API endpoints listed above. Two useful observations came from this first response: 1. The application is small and intentionally documented. That meant reading the page was more valuable than blind directory brute-forcing. 2. The landing page itself l

```bash
curl -sS -m 10 -i http://{target_ip}:5000/
```

**Expected:** HTTP/1.1 200 OK
Server: gunicorn
Date: Sun, 25 Oct 2026 13:09:04 GMT
Connection: keep-alive
Content-Type: text/html; charset=utf-8
Content-Length: 7120

### enumeration: 5.1 Enumerating the documented entry points

The first quick probe enumerated the obvious paths: Results:

```bash
for p in / /login /console /robots.txt /sitemap.xml \
         /.well-known/jwks.json /jwks.json /public.key /pubkey \
         /static/css/app.css; do
  curl -sS -m 10 -o /dev/null \
       -w "%{http_code} %{size_download} %{content_type}  $p\n" \
       "http://{target_ip}:5000$p"
done
```

### analysis: 5.2 Failure: guessing common key paths

What failed: The initial assumption was that the public key might be exposed through a standard JWKS endpoint (/.well-known/jwks.json) or a conventional filename such as /public.key or /pubkey. Why it failed: The challenge uses a custom filename, /pubkey.pem, which is not one of the usual JWKS conventions. All guessed variants returned 404. How the approach changed: Instead of continuing to guess key locations, the landing page and its API reference were read carefully. The page explicitly liste

**Expected:** GET /pubkey.pem    token signing public key

### analysis: 5.3 GET `/login` returned 405

What failed: A naive GET /login request returned: Why it failed: /login only accepts POST. The page is a single-page dashboard, not a traditional form-serving login page. How the approach changed: The request was changed to a JSON POST: That returned a valid JWT.

**Expected:** HTTP/1.1 405 METHOD NOT ALLOWED
Content-Type: text/html; charset=utf-8
Content-Length: 153
...
POST /login HTTP/1.1
Content-Type: application/json

{"username":"analyst","password":"analyst"}

### analysis: 5.4 Static JavaScript review

The landing page loaded /static/js/app.js. Reviewing it confirmed the API contract and the client-side handling: Login sends POST /login with JSON {username, password}. The token is read from state.token or the manual token input. /console is called with Authorization: Bearer . /console/fetch?url= is called with the same Authorization header and a URL-encoded url parameter. The diagnostics input accepts any URL typed by the user. No signing secret or private key was present in the JavaScript. Th

```javascript
fetch("/login", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    username: $("#username").value,
    password: $("#password").value
  })
})
```

**Expected:** fetch("/console/fetch?url=" + encodeURIComponent(url),
      { headers: { "Authorization": "Bearer " + tok } })

### analysis: 5.5 The published public key

The key was retrieved with: Response: The downloaded file was exactly 451 bytes, including the trailing newline. Preserving the exact bytes later turned out to matter for the HMAC signature. At this point the attack surface was clear:

```bash
curl -sS http://{target_ip}:5000/pubkey.pem
```

**Expected:** -----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA1xs4YBrjTwG7MdH1EpJr
YQPKQCbe04S8Rcou+IOpadXTJErjeZk2yMk92aaifFI1vqflIqOP+5mu3sUHe78D
kALbFX+fWpUWOCvliFcNgvalp8HgaSTC3srkBZhEPkSysUbgdu6Y2/6iaZ8rOk9l
CtUGP/v609iVNwR9tHKUPlyd+ZP3GkYfle86vL312D4e8fQoytZFB5giDRQUmy/v
B4DyWeyVuHoqzFTd+waw8t3ZPrINiTdlxdK1RrWmSV+VpYcUqbkMzzDSUE+XmOz1
XOS9Ru9tbcPzXwaXrevn9RPSeAH1pA/Gy09x1up845RWQODPgYoEv3+UEjSJCYo5
4QIDAQAB
-----END PUBLIC KEY-----

### analysis: 5.5 The published public key (command 2)

The key was retrieved with: Response: The downloaded file was exactly 451 bytes, including the trailing newline. Preserving the exact bytes later turned out to matter for the HMAC signature. At this point the attack surface was clear:

Documented artifact:
analyst credentials
        + published public key
        + RS256 token
        =  for JWT algorithm confusion

**Expected:** -----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA1xs4YBrjTwG7MdH1EpJr
YQPKQCbe04S8Rcou+IOpadXTJErjeZk2yMk92aaifFI1vqflIqOP+5mu3sUHe78D
kALbFX+fWpUWOCvliFcNgvalp8HgaSTC3srkBZhEPkSysUbgdu6Y2/6iaZ8rOk9l
CtUGP/v609iVNwR9tHKUPlyd+ZP3GkYfle86vL312D4e8fQoytZFB5giDRQUmy/v
B4DyWeyVuHoqzFTd+waw8t3ZPrINiTdlxdK1RrWmSV+VpYcUqbkMzzDSUE+XmOz1
XOS9Ru9tbcPzXwaXrevn9RPSeAH1pA/Gy09x1up845RWQODPgYoEv3+UEjSJCYo5
4QIDAQAB
-----END PUBLIC KEY-----

### analysis: 6.1 Logging in as the analyst

Response: Decoding the first two segments: This revealed the authorization model directly: sub identifies the subject. role is the privilege level used by the application. The token is signed with RS256.

```bash
curl -sS -X POST http://{target_ip}:5000/login \
     -H 'Content-Type: application/json' \
     -d '{"username":"analyst","password":"analyst"}'
```

**Expected:** {"token":"eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJhbmFseXN0Iiwicm9sZSI6ImFuYWx5c3QifQ.iTR41H0DwDflHZxWMguUD4tsM3ZdR-VJXF-bNC0FNmKQ4LcTT_Ftotagekhz5zHX6CPM0cHOVDTiW1_0Du6Rd63MdAURXXqWw89Lnp0eQTb5gjbCj5wOw2MSv2_ewORkoEU0hGK16G1NDgn00TcYaKI0TJxPZwtrG76QlPICZbLiHTA6syD3sSFS605bj65XMxtL6EqLpiDK6cAvYUj4QgInoCjBPa_YaiV5tgYUwihStqRBmhKUW_w8GIAPd6cPlOq2rMyIKz6uIkdP0b9bP2MS6q2mWCYL-5ZLPyf4TRyGQotXn95qv6ThZ8zhQk9yPUS0Qr_A1bKTPPPCdQcuTQ"}
...
{"alg":"RS256","typ":"JWT"}
{"sub":"analyst","role":"analyst"}

### analysis: 6.2 `/console` as the analyst

Response: This response was extremely helpful. It confirmed: The role is taken from the token. Admin diagnostics live at /console/fetch. An internal-only flag probe exists at http://127.0.0.1:5000/internal/flag. The application expects the attacker to reach that loopback URL from the server side.

```bash
curl -sS http://{target_ip}:5000/console \
     -H "Authorization: Bearer "
```

### analysis: 6.2 `/console` as the analyst (command 2)

Response: This response was extremely helpful. It confirmed: The role is taken from the token. Admin diagnostics live at /console/fetch. An internal-only flag probe exists at http://127.0.0.1:5000/internal/flag. The application expects the attacker to reach that loopback URL from the server side.

Documented artifact:
{
  "note": "Welcome, analyst (role=analyst). Admin diagnostics: /console/fetch?url= can pull a URL for health checks. Internal-only services live on the loopback interface, e.g. the ops flag probe at http://127.0.0.1:5000/internal/flag (server-side only).",
  "user": {
    "role": "analyst",
    "sub": "analyst"
  }
}

## Lessons Learned

- Read the application's own documentation first.
- The landing page disclosed the demo credentials, the API routes, the public key path, and the internal flag target.
- Guessing JWKS paths wasted time that reading the page would have saved.
- A published public key plus a JWT is a strong algorithm-confusion signal.
- Test RS256 → HS256 early whenever the verifier might trust the alg header.
- Algorithm confusion with the public key was the working path.

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Aegis_Ops_Console_Writeup.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Aegis_Ops_Console_Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

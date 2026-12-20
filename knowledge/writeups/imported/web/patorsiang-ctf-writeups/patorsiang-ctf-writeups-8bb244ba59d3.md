# Helios

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B5EA979518E25E21`
> Repository: patorsiang/ctf-writeups
> Original path: events/2026/secplayground-hackloween/helios/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2026/secplayground-hackloween/helios/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** SECPlayground Hackloween CTF 2026
**Difficulty:** 

## Description

Read the Helios control-plane recovery secret out of the credential vault at /vault on the Helios Ops Portal. You have no credentials, no mailbox, and the vault is gated on a realm role that only the platform administrators hold.

## Concept

The solve chained an unrestricted path traversal in the public runbook renderer with plaintext credentials in the Keycloak realm import. The import identified the only platform-admin user. Those credentials granted access through the portal's login form, and the resulting Flask session could read /vault.

## Objective

Reproduce the documented solution for Helios and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Path Traversal and Realm Export
- Path Traversal and Realm Export (command 2)
- 4. Log in through the portal

## Tools

python, file

## Phases

### recon: Reconnaissance

GET / showed a Flask portal in front of Keycloak. The page named realm helios and client helios-portal, and linked to: /vault, restricted to holders of the platform-admin realm role. /realms/helios/account/, the Keycloak account console. /realms/helios/login-actions/reset-credentials?client_id=helios-portal, for password reset. /ops/runbooks, a public runbook index. GET /ops/runbooks listed five documents: access-review.md, backup.md, idp.md, index.md, and oncall.md. Its footer said, “The render

**Expected:** # Helios SSO — Keycloak

* Product: Keycloak 26.7.1, single node, dev-file (H2) store.
* Bound to 127.0.0.1:8081; the edge publishes it under /realms/, /resources/ and /admin/.
* Realm: `helios`. It is imported at boot from:

      /opt/keycloak/data/import/realm-helios.json

  That file is the source of truth for clients, roles, users and role mappings.
  To review who holds a realm role, read the export — do not query the admin API,
  which is rate-limited on this host.
* Self-service password recovery is enabled realm-wide. Recovery links are mailed
  to the address on file and expire after 5 minutes.
* Mail leaves through the local sink on 127.0.0.1:1025; nothing reaches the public
  internet from this host.

### analysis: Path Traversal and Realm Export

The renderer accepted a plain traversal in the doc parameter: The response was 200 OK with Content-Type: text/plain; charset=utf-8 and contained the complete realm import. A URL-encoded traversal behaved the same way. A double-encoded traversal returned 404 no such runbook: ..., showing that the query string was decoded once before the unsanitized filesystem read. The export contained user passwords in plaintext, along with realm-role assignments. Its realm roles included platform-admin and staf

Documented artifact:
GET /ops/runbook?doc=../../../../opt/keycloak/data/import/realm-helios.json

**Expected:** returned 404 no such runbook: .

### analysis: Path Traversal and Realm Export (command 2)

The renderer accepted a plain traversal in the doc parameter: The response was 200 OK with Content-Type: text/plain; charset=utf-8 and contained the complete realm import. A URL-encoded traversal behaved the same way. A double-encoded traversal returned 404 no such runbook: ..., showing that the query string was decoded once before the unsanitized filesystem read. The export contained user passwords in plaintext, along with realm-role assignments. Its realm roles included platform-admin and staf

Documented artifact:
{
  "username": "k.thepsuwan",
  "email": "k.thepsuwan@helios.internal",
  "credentials": [
    {
      "type": "password",
      "value": "Wq5-Helios-Platform-2026-nH",
      "temporary": false
    }
  ],
  "realmRoles": ["default-roles-helios", "platform-admin", "staff"]
}

**Expected:** returned 404 no such runbook: .

### analysis: 4. Log in through the portal

The portal's /login page was a plain HTML form. A bearer token sent directly to /vault received a 302 redirect to /login with the flash message “Sign in with your Helios account to continue.” The portal required its own session cookie. Submitting the recovered credentials to the portal form returned 302 FOUND, redirected to /vault, and set a Flask session cookie: The Flask backend performed the Keycloak password-grant exchange server-side. This flow used the portal form and its session cookie, n

Documented artifact:
POST /login
username=k.thepsuwan&password=<REDACTED_SECRET>

**Expected:** returned 302 FOUND, redirected to /vault, and set a Flask session cookie: The Flask backend performed the Keycloak password-grant exchange server-side.

### analysis: 5. Read and submit the secret

Request /vault with the new session cookie. It returned 200 OK, identified Kanya Thepsuwan (k.thepsuwan), showed the platform-admin role, and displayed: The flag was submitted through the in-game ANSWER box and confirmed correct. The score changed from 140 to 170, and the live feed recorded “Ostrich00 Captured Helios +30”. After capture, the Helios VM timed out while other hosts remained reachable from the same network. This is consistent with VM teardown or recycling; the challenge was solved a

**Expected:** Helios control-plane recovery secret
<REDACTED_FLAG>

### exploitation: Exploit / Script

solve.py automates the full chain: fetch the realm export through traversal, select the enabled platform-admin user, submit credentials through /login, retain the Flask session cookie, read /vault, and extract the flag with a regular expression. It uses only Python's standard-library urllib and http.cookiejar modules. The script ran against the live target before the VM went down and printed the flag end-to-end. test_solve.py contains three offline tests for find_platform_admin, using the realm

```bash
uv run --with pytest pytest test_solve.py
```

## Lessons Learned

- A file used only at boot still belongs to the attack surface if an endpoint can be tricked into reading arbitrary paths.
- An extension allow-list does not prevent path traversal. File-reading endpoints should confine resolved paths to the intended directory.
- Keycloak realm exports are administrative bootstrap artifacts, not secret-safe configuration files. This export contained plaintext passwords and role assignments.
- Trusting an identity provider's role claim can work when credentials remain protected. Here, the credentials were exposed, so the portal's role-based gate could be satisfied.
- A public OIDC client with the direct-grant flow enabled made it possible to validate the recovered credential at Keycloak separately from the portal's session-cookie requirement.

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `events/2026/secplayground-hackloween/helios/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2026/secplayground-hackloween/helios/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

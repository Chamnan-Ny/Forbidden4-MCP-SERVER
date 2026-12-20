# Authentication bypass via OAuth implicit flow

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F46881B52B55A601`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/OAuth-Authentication/OAuth-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/OAuth-Authentication/OAuth-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `authentication_bypass`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Authentication bypass via OAuth implicit flow! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Authentication bypass via OAuth implicit flow! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Authentication bypass via OAuth implicit flow and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Exploitation

## Tools

burpsuite

## Phases

### recon: Reconnaissance

Home page: In here, we can go to the "My account" link to login. Let's click that and intercept the requests via Burp Suite: When we clicked that link, we'll be redirected to /social-login: Then, it'll send a GET request to /auth, with parameter client_id, redirect_uri, response_type, nonce, and scope. Which indicates that it's using OAuth. Authorization code grant type:* i. Authorization request: Now, we've send a request to the OAuth service's /auth endpoint asking for permission to access spe

### exploitation: Exploitation

Now we knew this lab's OAuth is implemented the implicit grant type, which is mainly recommended for single-page applications. In this flow, the access token is sent from the OAuth service to the client application via the user's browser as a URL fragment. The client application then accesses the token using JavaScript. The trouble is, if the application wants to maintain the session after the user closes the page, it needs to store the current user data (normally a user ID and the access token)

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/OAuth-Authentication/OAuth-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/OAuth-Authentication/OAuth-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

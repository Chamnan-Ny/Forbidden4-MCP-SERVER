# cart blanche

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-782C26669DFFE121`
> Repository: PWrWhiteHats/BtS-2026-Writeups
> Original path: web/cart-blanche/solution/README.md
> Source: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/web/cart-blanche/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** Unknown
**Difficulty:** 

## Description

We start by identifying the users on the WordPress instance using the REST API. From the output, we identify a target user: Grant with ID: 2. Next, we register a new account (guest@example.com) to gain a foothold as a low-privileged user. During our exploration, we discovered several interesting legacy endpoints under the /wp-json/legacy/v1 namespace: 1. /wp-json/legacy/v1/get-token 2. /wp-json/legacy/v1/change-email 3. /wp-json/legacy/v1/mailbox 4. /wp-json/legacy/v1/update-avatar

## Concept

We start by identifying the users on the WordPress instance using the REST API. From the output, we identify a target user: Grant with ID: 2. Next, we register a new account (guest@example.com) to gain a foothold as a low-privileged user. During our exploration, we discovered several interesting legacy endpoints under the /wp-json/legacy/v1 namespace: 1. /wp-json/legacy/v1/get-token 2. /wp-json/legacy/v1/change-email 3. /wp-json/legacy/v1/mailbox 4. /wp-json/legacy/v1/update-avatar

## Objective

Reproduce the documented solution for cart blanche and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Initial Enumeration
- Fetching the JWT
- Exploiting Mass Assignment
- 3. Gaining a Foothold (File Upload)

## Tools

curl, file

## Phases

### enumeration: 1. Initial Enumeration

We start by identifying the users on the WordPress instance using the REST API. From the output, we identify a target user: Grant with ID: 2. Next, we register a new account (guest@example.com) to gain a foothold as a low-privileged user. During our exploration, we discovered several interesting legacy endpoints under the /wp-json/legacy/v1 namespace: 1. /wp-json/legacy/v1/get-token 2. /wp-json/legacy/v1/change-email 3. /wp-json/legacy/v1/mailbox 4. /wp-json/legacy/v1/update-avatar

```bash
curl '/wp-json/wp/v2/users'
```

**Expected:** output, we identify a target user: Grant with ID: 2.

### analysis: Fetching the JWT

Using our session cookies and the nonce, we request a token:

```bash
curl '/wp-json/legacy/v1/get-token' \
    -b 'wordpress_logged_in_...=[COOKIE_DATA]' \
    -H 'X-WP-Nonce: '
```

### exploitation: Exploiting Mass Assignment

The /change-email endpoint is vulnerable to Mass Assignment. By providing the ID parameter in the POST body, we can change the email address of any user ID, not just our own. We will change Grant's (ID 2) email to our own (guest@example.com).

```bash
curl '/wp-json/legacy/v1/change-email' \
    -b 'wordpress_logged_in_...=[COOKIE_DATA]' \
    -H 'X-WP-Nonce: ' \
    -d 'email=guest@example.com&token=<REDACTED_SECRET>'
```

### exploitation: 3. Gaining a Foothold (File Upload)

With elevated privileges, we aim for Remote Code Execution. We prepare a PHP payload disguised as an image named payload.png.php. This script searches the wp-config.php file for the flag pattern (BtSCTF). payload.png.php: We upload this file using the legacy update-avatar endpoint: The server stores the file in the uploads directory (e.g., /wp-content/uploads/2026/05/payload.png.php).

### exploitation: 3. Gaining a Foothold (File Upload) (command 2)

With elevated privileges, we aim for Remote Code Execution. We prepare a PHP payload disguised as an image named payload.png.php. This script searches the wp-config.php file for the flag pattern (BtSCTF). payload.png.php: We upload this file using the legacy update-avatar endpoint: The server stores the file in the uploads directory (e.g., /wp-content/uploads/2026/05/payload.png.php).

```bash
curl '/wp-json/legacy/v1/update-avatar' \
    -b 'wordpress_logged_in_...=[GRANT_COOKIE_DATA]' \
    -F 'token=' \
    -F 'avatar=@payload.png.php'
```

## Source

- Repository: `PWrWhiteHats/BtS-2026-Writeups`
- Path: `web/cart-blanche/solution/README.md`
- Commit: `64019cc2850bad31610780ce87689b74d3dc3977`
- URL: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/web/cart-blanche/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

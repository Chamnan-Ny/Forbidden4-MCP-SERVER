# NexaCore Source Leak

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C04E9DA6FE533F1B`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/web/NexaCore Source Leak.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/web/NexaCore%20Source%20Leak.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** BunaByte
**Difficulty:** 

## Description

A standard corporate landing page for "NexaCore Solutions" with sections: Home, About Us, Services, Contact. Nothing interesting in the visible content — the secret lives in a client-side JavaScript asset.

## Concept

A standard corporate landing page for "NexaCore Solutions" with sections: Home, About Us, Services, Contact. Nothing interesting in the visible content — the secret lives in a client-side JavaScript asset.

## Objective

Reproduce the documented solution for NexaCore Source Leak and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Reconnaissance (command 2)
- Reconnaissance (command 3)
- Solution

## Tools

curl, file

## Phases

### recon: Reconnaissance

1. Fetch the target website 2. Inspect the HTML source — two external asset references: These are the client-side assets mentioned in the challenge description. 3. Check style.css — only standard CSS styling, no secrets:

```bash
curl https://d2viy2hhbgxlbmdlzm9yaw5zyq.bunabyte.com/
```

### recon: Reconnaissance (command 2)

1. Fetch the target website 2. Inspect the HTML source — two external asset references: These are the client-side assets mentioned in the challenge description. 3. Check style.css — only standard CSS styling, no secrets:

Documented artifact:

### recon: Reconnaissance (command 3)

1. Fetch the target website 2. Inspect the HTML source — two external asset references: These are the client-side assets mentioned in the challenge description. 3. Check style.css — only standard CSS styling, no secrets:

```bash
curl https://d2viy2hhbgxlbmdlzm9yaw5zyq.bunabyte.com/style.css
```

### exploitation: Solution

1. Fetch js/main.js The file contains: A DOMContentLoaded handler for form submission An initAnalyticsTracker() function A generateSessionId() function A trackPageView() function 2. Spot the suspicious object. Inside trackPageView(): The comment //WHAT A HACKER!!! above it draws attention. The variable name _legacyConfig and the comment "Developer note: Legacy API token configuration. Do not expose in production!" are clearly intentional hints that this is the secret. 3. Decode the base64 string

```bash
curl https://d2viy2hhbgxlbmdlzm9yaw5zyq.bunabyte.com/js/main.js
```

**Expected:** [REDACTED]

### exploitation: Solution (command 2)

1. Fetch js/main.js The file contains: A DOMContentLoaded handler for form submission An initAnalyticsTracker() function A generateSessionId() function A trackPageView() function 2. Spot the suspicious object. Inside trackPageView(): The comment //WHAT A HACKER!!! above it draws attention. The variable name _legacyConfig and the comment "Developer note: Legacy API token configuration. Do not expose in production!" are clearly intentional hints that this is the secret. 3. Decode the base64 string

```javascript
const _legacyConfig = {
    debugMode: false,
    apiToken: "QkJ7d2FpdF95b3VfZ290X2l0X2h1aH0",
    env: "production"
};
```

**Expected:** [REDACTED]

### exploitation: Solution (command 3)

1. Fetch js/main.js The file contains: A DOMContentLoaded handler for form submission An initAnalyticsTracker() function A generateSessionId() function A trackPageView() function 2. Spot the suspicious object. Inside trackPageView(): The comment //WHAT A HACKER!!! above it draws attention. The variable name _legacyConfig and the comment "Developer note: Legacy API token configuration. Do not expose in production!" are clearly intentional hints that this is the secret. 3. Decode the base64 string

```bash
echo "QkJ7d2FpdF95b3VfZ290X2l0X2h1aH0" | base64 -d
```

**Expected:** [REDACTED]

## Lessons Learned

- Always inspect all client-side assets loaded by a web page, especially JavaScript files.
- Developers frequently leave hardcoded secrets (API tokens, passwords, flags) in JavaScript files, thinking they are safe because they are not directly visible in the HTML.
- Base64 is not encryption — it is encoding. Never put sensitive data in client-side code, even if base64-encoded.
- The challenge name "Source Leak" hints that the source code (JS files) contains leaked secrets.
- A very similar exercise in hunting base64 blobs inside JS files is [[Source Code Treasure]].

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/web/NexaCore Source Leak.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/web/NexaCore%20Source%20Leak.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

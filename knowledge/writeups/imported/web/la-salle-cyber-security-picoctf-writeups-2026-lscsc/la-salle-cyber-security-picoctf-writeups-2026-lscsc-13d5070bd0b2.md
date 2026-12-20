# Old Sessions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AEF74B825DBEC6BF`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: Web Exploitation/old_sessions.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Web%20Exploitation/old_sessions.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Proper session timeout controls are critical for securing user accounts. If a user logs in on a public computer and does not log out, their session may remain active. An attacker could later reuse that session and access the account without credentials. The goal is to find the flag by exploiting this session behavior.

## Concept

The challenge provides a website with a login page. After registering and logging in, the browser receives a session cookie: Inspecting the site content reveals a comment mentioning a hidden page: This suggests that the server may expose stored session data.

## Objective

Reproduce the documented solution for Old Sessions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Discovering Active Sessions
- Exploit

## Phases

### analysis: Initial Analysis

The challenge provides a website with a login page. After registering and logging in, the browser receives a session cookie: Inspecting the site content reveals a comment mentioning a hidden page: This suggests that the server may expose stored session data.

Documented artifact:
session=-R_ax3yHoYvnvNHvi8PEs7x07SeURHdZ1kHXts5jfTw

**Expected:** reveals a comment mentioning a hidden page: This suggests that the server may expose stored session data.

### analysis: Initial Analysis (command 2)

The challenge provides a website with a login page. After registering and logging in, the browser receives a session cookie: Inspecting the site content reveals a comment mentioning a hidden page: This suggests that the server may expose stored session data.

```bash
/sessions
```

**Expected:** reveals a comment mentioning a hidden page: This suggests that the server may expose stored session data.

### recon: Discovering Active Sessions

Navigate to: The page displays active sessions and associated users: This reveals the admin session ID.

Documented artifact:
1) session:I1TR0FH2v9qYA04ZTioVlJVhbBYGIPcg2vDBP6IcrIQ {'_permanent': True, 'key': 'admin'}

2) session:-R_ax3yHoYvnvNHvi8PEs7x07SeURHdZ1kHXts5jfTw {'_permanent': True, 'key': 'test'}

**Expected:** http://site/sessions

### exploitation: Exploit

Replace the session cookie in the browser with the admin session: Reload the page while authenticated as the admin. The flag becomes visible.

Documented artifact:
session=I1TR0FH2v9qYA04ZTioVlJVhbBYGIPcg2vDBP6IcrIQ

## Lessons Learned

- Sessions must expire after a reasonable time
- Exposed session identifiers allow attackers to hijack accounts
- Sensitive endpoints should never reveal session data
- Browser developer tools make cookie manipulation easy

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `Web Exploitation/old_sessions.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Web%20Exploitation/old_sessions.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

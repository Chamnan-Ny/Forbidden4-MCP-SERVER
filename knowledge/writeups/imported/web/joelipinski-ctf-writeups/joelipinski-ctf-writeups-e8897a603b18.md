# SANS Holiday Hack Challenge '25

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FF13DFED60B98168`
> Repository: JoeLipinski/CTF-Writeups
> Original path: markdown/SANS Holiday Hack Challenge '25/Spare Key.md
> Source: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/SANS%20Holiday%20Hack%20Challenge%20'25/Spare%20Key.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Introduction 2. Setup 3. Enumeration 4. Exploitation 5. Post-Exploitation/Flag 6. Lessons Learned 7. References

## Concept

1. Introduction 2. Setup 3. Enumeration 4. Exploitation 5. Post-Exploitation/Flag 6. Lessons Learned 7. References

## Objective

Reproduce the documented solution for SANS Holiday Hack Challenge '25 and recover the flag.

## Prerequisites

- Operating System: Kali Tools Used: #BrowserDevTools, #BurpSuite

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analyze `script.js
- Analyze `script.js` (command 2)
- Manipulate the `resourceId
- Manipulate the `resourceId` (command 2)

## Tools

burpsuite, file

## Phases

### analysis: Analyze `script.js`

toggleForms(): Swaps the visible form between login and register. getResourceId(): Retrieves resourceId from: 1. URL query parameter ?resourceId=... 2. Falls back to localStorage.getItem('resourceId') checkUsername(username): Debounces input, then fetches: attemptRegister(): Constructs a fetch POST to: Key finding: The resourceId is embedded in all API requests but is sourced entirely from client-controlled storage (URL params or localStorage). The server uses it to scope the registration to a s

```bash
/userAvailable?username=&resourceId=
```

### analysis: Analyze `script.js` (command 2)

toggleForms(): Swaps the visible form between login and register. getResourceId(): Retrieves resourceId from: 1. URL query parameter ?resourceId=... 2. Falls back to localStorage.getItem('resourceId') checkUsername(username): Debounces input, then fetches: attemptRegister(): Constructs a fetch POST to: Key finding: The resourceId is embedded in all API requests but is sourced entirely from client-controlled storage (URL params or localStorage). The server uses it to scope the registration to a s

```bash
/register?resourceId=
```

### exploitation: Manipulate the `resourceId`

Set a custom resourceId via the URL parameter when loading the page: Or set it directly in the browser console:

Documented artifact:
http:///?resourceId=

### exploitation: Manipulate the `resourceId` (command 2)

Set a custom resourceId via the URL parameter when loading the page: Or set it directly in the browser console:

```javascript
localStorage.setItem('resourceId', '');
```

## Lessons Learned

- Client-side resourceId is not an access control boundary: Any value sourced from URL parameters or localStorage is fully attacker-controlled. The server must validate that the requesting user is authorized to access or create resources under the provided ID.
- JavaScript source review is essential: Browser DevTools → Sources reveals business logic that would be hidden in a compiled application. Always review client-side JS for API endpoint names, parameter names, and authentication logic before testing a web app.
- Insecure Direct Object Reference (IDOR): The resourceId pattern is a classic IDOR surface — if the server doesn't check authorization, any valid-looking ID can be used to access or modify another user's resources.
- Debounce + fetch = real-time API calls: The checkUsername() debounce pattern reveals that the /userAvailable endpoint exists and can be probed without submitting a full form, giving a low-noise way to enumerate valid usernames.

## Source

- Repository: `JoeLipinski/CTF-Writeups`
- Path: `markdown/SANS Holiday Hack Challenge '25/Spare Key.md`
- Commit: `5252d88d73c4d69499573bae113eeee6ccca2699`
- URL: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/SANS%20Holiday%20Hack%20Challenge%20'25/Spare%20Key.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# C Style Login

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1171FDA99829B4AD`
> Repository: AnouarVision/ctf-writeups
> Original path: Olicyber/OIC/Web Security/18 - CStyleLogin/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/18%20-%20CStyleLogin/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `prototype_pollution`
**Platform:** Unknown
**Difficulty:** 

## Description

Can you guess my password? A login form that uses strcmp() to compare passwords. The vulnerability is in the behavior of strcmp() with PHP's type juggling.

## Concept

When visiting the site, we immediately notice the presence of a link to the source code (/?source). Examining it, we find the vulnerable PHP code: The access condition is: The flag is printed when strcmp() returns 0, meaning the two arguments are equal.

## Objective

Reproduce the documented solution for C Style Login and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Source Code Analysis
- Step 1 — Source Code Analysis (command 2)
- Step 2 — Vulnerability Identification
- Step 3 — Exploitation

## Tools

burpsuite, curl

## Phases

### exploitation: Step 1 — Source Code Analysis

When visiting the site, we immediately notice the presence of a link to the source code (/?source). Examining it, we find the vulnerable PHP code: The access condition is: The flag is printed when strcmp() returns 0, meaning the two arguments are equal.

```php
Wrong Password';
  }
}
?>
```

**Expected:** returns 0, meaning the two arguments are equal.

### exploitation: Step 1 — Source Code Analysis (command 2)

When visiting the site, we immediately notice the presence of a link to the source code (/?source). Examining it, we find the vulnerable PHP code: The access condition is: The flag is printed when strcmp() returns 0, meaning the two arguments are equal.

```php
if (strcmp($_POST['password'], $password) == 0)
```

**Expected:** returns 0, meaning the two arguments are equal.

### analysis: Step 2 — Vulnerability Identification

The vulnerability lies in how strcmp() behaves in PHP when receiving non-string arguments: PHP < 8: strcmp(array, string) returns NULL instead of an integer. NULL == 0 is true in PHP because of loose comparison (type juggling). As a result, the check becomes: The flag is returned without knowing the actual password.

Documented artifact:
strcmp([], $password) → NULL
NULL == 0             → true

**Expected:** returns NULL instead of an integer.

### exploitation: Step 3 — Exploitation

The HTML form always sends password as a string. To send an array to the server, you must manipulate the HTTP request directly. Method 1 — curl: Method 2 — Burp Suite: 1. Capture a POST request from the form 2. Modify the body from password=<REDACTED_SECRET> to password[]= 3. Send the modified request The [] suffix causes PHP to interpret password as an array instead of a string.

```bash
curl -X POST http://clogin.challs.olicyber.it \
     -d "password[]="
```

### analysis: Step 4 — Output

The response will contain the flag: Note: PHP will also emit a warning: This confirms exactly the behavior being exploited: strcmp() received an array, returned NULL and the loose comparison granted access.

Documented artifact:
flag{...}

**Expected:** Warning: strcmp() expects parameter 1 to be string, array given

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `Olicyber/OIC/Web Security/18 - CStyleLogin/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/18%20-%20CStyleLogin/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

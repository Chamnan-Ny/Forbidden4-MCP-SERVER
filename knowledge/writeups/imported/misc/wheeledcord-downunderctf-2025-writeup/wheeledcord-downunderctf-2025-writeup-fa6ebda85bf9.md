# corporate cliche

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3F1534A0E80E89E9`
> Repository: WheeledCord/DownUnderCTF-2025-Writeup
> Original path: corporate_cliche/WRITEUP.md
> Source: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/corporate_cliche/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

corporate-cliche =============== ok so this is a basic buffer overflow challenge. pretty straightforward once you look at the code.

## Concept

classic mistake - they use gets() to read the password which doesn't check bounds, while username uses proper fgets() with size limits. in memory, the variables are laid out like this: since gets() doesn't check bounds, we can overflow the password buffer and overwrite the username field.

## Objective

Reproduce the documented solution for corporate cliche and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- the challenge
- the vulnerability
- exploitation

## Tools

python, file

## Phases

### analysis: the challenge

we get this "secure email system" that has admin credentials but blocks you from logging in as admin directly. the vulnerable code is in email_server.c: the admin password is those unicode flag emojis: 🇦🇩🇲🇮🇳

```c
char password[32];
char username[32];

printf("Enter your username: ");
fgets(username, sizeof(username), stdin);
username[strcspn(username, "\n")] = 0;

if (strcmp(username, "admin") == 0) {
    printf("-> Admin login is disabled. Access denied.\n");
    exit(0);
}

printf("Enter your password: ");
gets(password);  // vuln here
```

### analysis: the vulnerability

classic mistake - they use gets() to read the password which doesn't check bounds, while username uses proper fgets() with size limits. in memory, the variables are laid out like this: since gets() doesn't check bounds, we can overflow the password buffer and overwrite the username field.

**Expected:** | 32 bytes  |  32 bytes |
| PASSWORD  |  USERNAME |

### exploitation: exploitation

the plan is: 1. login as "guest" initially (bypasses the admin check) 2. overflow the password buffer to overwrite username with "admin" 3. use the real admin password so the credential check passes payload structure: admin_password + \x00 + padding + "admin" + \x00 since strcmp() uses null bytes to determine string length, we need proper null terminators. when we send this as the password, it overwrites the username in memory. the program then checks if username (now "admin") matches and if the

```python
payload = "🇦🇩🇲🇮🇳".encode('utf-8') + b"\x00"
payload += b"A" * (32 - len("🇦🇩🇲🇮🇳".encode('utf-8') + b"\x00"))  
payload += b"admin\x00"
```

## Source

- Repository: `WheeledCord/DownUnderCTF-2025-Writeup`
- Path: `corporate_cliche/WRITEUP.md`
- Commit: `0b5d25fadda7a8e17ec3c153c3a66d22c721fab7`
- URL: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/corporate_cliche/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# X-Men

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46A4793A33B5F2B8`
> Repository: Dvd848/CTFs
> Original path: 2025_AppSec-IL/X-Men.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_AppSec-IL/X-Men.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2025 AppSec IL
**Difficulty:** 

## Description

Welcome to Xavier's School for Gifted Youngsters! The X-Men Academy has launched a new member portal where students can search for other academy members. Storm has reported suspicious behavior with the search functionality, and Professor Xavier suspects there might be security vulnerabilities. Your mission: Find a way to access information that shouldn't be publicly available. Some academy members have special privileges and access to classified data. Can you uncover the academy's secrets?

## Concept

Welcome to Xavier's School for Gifted Youngsters! The X-Men Academy has launched a new member portal where students can search for other academy members. Storm has reported suspicious behavior with the search functionality, and Professor Xavier suspects there might be security vulnerabilities. Your mission: Find a way to access information that shouldn't be publicly available. Some academy members have special privileges and access to classified data. Can you uncover the academy's secrets?

## Objective

Reproduce the documented solution for X-Men and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl

## Phases

### exploitation: Solution

The attached website contained a form to search for members according to their username: Searching for "admin" returns "Not Authorized". From the form submit button, we know the database is stored in XML. We can also search for special characters to try and trigger an error: Indeed, we can see that XPath is used under the hood. It's likely the backend is doing something like: If the input is directly inserted into this XPath query without proper escaping, we can manipulate the structure. We can

Documented artifact:

    
        
        Search XML Database
    

    
        UsernameRoleSecret
    
     
        cyclopsfield_leaderLeading the X-Men is tough!
        stormweather_controllerI command the skies!
        wolverineberserkerHealing factor saves me every time.
        jeantelepathThe Phoenix is within me.

**Expected:** returns "Not Authorized".

### exploitation: Solution (command 2)

The attached website contained a form to search for members according to their username: Searching for "admin" returns "Not Authorized". From the form submit button, we know the database is stored in XML. We can also search for special characters to try and trigger an error: Indeed, we can see that XPath is used under the hood. It's likely the backend is doing something like: If the input is directly inserted into this XPath query without proper escaping, we can manipulate the structure. We can

```bash
┌──(user@kali3)-[/media/sf_CTFs/appsec/xmen]
└─$ curl 'https://x-men.appsecil.ctf.today/profile' \
  -X POST -s -L \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  -H 'Cookie: session=eyJ1c2VybmFtZSI6InRlc3QifQ.aD3K3A.W0E6jc88uokOguEp6Snm2luJp28' \
  --data-raw 'search=admin' | grep alert
                            Not Authorized
```

**Expected:** returns "Not Authorized".

### exploitation: Solution (command 3)

The attached website contained a form to search for members according to their username: Searching for "admin" returns "Not Authorized". From the form submit button, we know the database is stored in XML. We can also search for special characters to try and trigger an error: Indeed, we can see that XPath is used under the hood. It's likely the backend is doing something like: If the input is directly inserted into this XPath query without proper escaping, we can manipulate the structure. We can

Documented artifact:
┌──(user@kali3)-[/media/sf_CTFs/appsec/xmen]
└─$ curl 'https://x-men.appsecil.ctf.today/profile' \
  -X POST -s -L \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  -H 'Cookie: session=eyJ1c2VybmFtZSI6InRlc3QifQ.aD3K3A.W0E6jc88uokOguEp6Snm2luJp28' \
  --data-raw "search=%27" | grep alert
                            XPath query failed: Invalid predicate

**Expected:** returns "Not Authorized".

## Source

- Repository: `Dvd848/CTFs`
- Path: `2025_AppSec-IL/X-Men.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_AppSec-IL/X-Men.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

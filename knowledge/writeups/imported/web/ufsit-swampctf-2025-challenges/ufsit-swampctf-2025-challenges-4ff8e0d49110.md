# SwampTech Solutions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-132E99714A304356`
> Repository: ufsit/SwampCTF-2025-Challenges
> Original path: web/SwampTech_Solutions/README.MD
> Source: https://github.com/ufsit/SwampCTF-2025-Challenges/blob/c279baf433ddc9ebf417d5e086603aceba5b19b7/web/SwampTech_Solutions/README.MD
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** SwampCTF 2025 Challenges
**Difficulty:** 

## Description

Navigate to /login.php Use the hardcoded credentials: You will be redirected to /dashboard.php

## Concept

Navigate to /login.php Use the hardcoded credentials: You will be redirected to /dashboard.php

## Objective

Reproduce the documented solution for SwampTech Solutions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Login Page
- Step 2: Cookie Manipulation
- Step 5: XXE Exploit
- Notes

## Tools

burpsuite, file, docker

## Phases

### analysis: Step 1: Login Page

Navigate to /login.php Use the hardcoded credentials: You will be redirected to /dashboard.php

**Expected:** guest:iambutalowlyguest

### analysis: Step 2: Cookie Manipulation

Inspect the cookie value. It is an MD5 hash of the username/role 'guest'. guest → 084e0343a0486ff05530df6c705c8bb4 admin → 21232f297a57a5a743894a0e4a801fc3 Update your cookie to the md5 hash of 'admin': Now you can access the admin page at /adminpage.php

**Expected:** 21232f297a57a5a743894a0e4a801fc3

### exploitation: Step 5: XXE Exploit

Replace the decoded XML data with the following XXE payload: Note: The php://filter/convert.base64-encode wrapper is used because the flag may contain characters that would otherwise break the XML syntax.*

Documented artifact:

]>

    &xxe;
    emailhere

### analysis: Notes

Make sure to properly URL-encode the XML payload as needed. If something doesn’t render or process correctly, verify the structure of your request and try again. The fix for /flag.txt being accessible without authentication (if cookies are removed) is not present in this version. This issue is caused because the application files rely on .htaccess rules for protection, which are effective under Apache but not applicable in the Docker environment, as it runs on Nginx. To apply similar protection

Documented artifact:
location = /flag.txt {
    deny all;
}

## Source

- Repository: `ufsit/SwampCTF-2025-Challenges`
- Path: `web/SwampTech_Solutions/README.MD`
- Commit: `c279baf433ddc9ebf417d5e086603aceba5b19b7`
- URL: https://github.com/ufsit/SwampCTF-2025-Challenges/blob/c279baf433ddc9ebf417d5e086603aceba5b19b7/web/SwampTech_Solutions/README.MD

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

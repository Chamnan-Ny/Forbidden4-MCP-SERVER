# Redirecting...

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4274169C5B10A73C`
> Repository: Dvd848/CTFs
> Original path: 2024_GoogleCTF_BQ/Doors_Everywhere_Part_I.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/Doors_Everywhere_Part_I.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2024 GoogleCTF BQ
**Difficulty:** 

## Description

A security update about profiles? There's no way there could be a flag there. Unless? A website was attached.

## Concept

A security update about profiles? There's no way there could be a flag there. Unless? A website was attached.

## Objective

Reproduce the documented solution for Redirecting... and recover the flag.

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

The website homepage linked to a login page: After logging in with guest credentials as suggested above, we are presented with an update from the admin: We recently fixed a bug where users who weren't logged in would be able to view the profile page of any user on the site. Let us know if the fix causes any problems. posted by: admin In addition, the page's navigation menu contained links to a few special pages: Visiting /profile redirects us to /profile/guest: Let's follow the redirect: What ha

Documented artifact:
Welcome! Try out our service!

**User:** guest
 
**Password:** guest

### exploitation: Solution (command 2)

The website homepage linked to a login page: After logging in with guest credentials as suggested above, we are presented with an update from the admin: We recently fixed a bug where users who weren't logged in would be able to view the profile page of any user on the site. Let us know if the fix causes any problems. posted by: admin In addition, the page's navigation menu contained links to a few special pages: Visiting /profile redirects us to /profile/guest: Let's follow the redirect: What ha

Documented artifact:
- [Profile](/profile)

- [Send secret message](/send)

### exploitation: Solution (command 3)

The website homepage linked to a login page: After logging in with guest credentials as suggested above, we are presented with an update from the admin: We recently fixed a bug where users who weren't logged in would be able to view the profile page of any user on the site. Let us know if the fix causes any problems. posted by: admin In addition, the page's navigation menu contained links to a few special pages: Visiting /profile redirects us to /profile/guest: Let's follow the redirect: What ha

```bash
┌──(user@kali3)-[/media/sf_CTFs/google/Doors_Everywhere_Part_I]
└─$ curl 'https://secuweb-web.2024-bq.ctfcompetition.com/profile' -H "Cookie: session=$session"

html

Redirecting...

You should be redirected automatically to the target URL: [/profile/guest](/profile/guest). If not, click the link.
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2024_GoogleCTF_BQ/Doors_Everywhere_Part_I.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/Doors_Everywhere_Part_I.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

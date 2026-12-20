# ToH Weddingwriteup @ ToH CTF 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-655CA4D76942C33D`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: web/web-tohwedding/solution/README.md
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/web/web-tohwedding/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

1. TL;DR 2. Source code 3. Exploitation 4. Exploit script

## Concept

1. TL;DR 2. Source code 3. Exploitation 4. Exploit script

## Objective

Reproduce the documented solution for ToH Weddingwriteup @ ToH CTF 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Source code
- 3. Exploitation

## Tools

python, file

## Phases

### exploitation: 2. Source code

You find provided a PHP application that handles dummy RSVPs. The flag is stored in the rsvp_X.csv file, which is technically accessible to everyone but since X is uniformly randomly generated and thus not predictable, hence you cannot access it directly. There is something funny with the lang.php file: In lines 4:26 we can see that even though we sanitize the lang parameter when coming from the GET request, we do not sanitize it when it comes from the session or cookie. While we can't control t

```php
// lang.php
1:
```

### exploitation: 3. Exploitation

As explained in this guide, PHP by default comes with the pearcmd.php file, which is a command line interface for the PEAR package manager. This file is usually located in the /usr/local/lib/php/ directory, but it can vary depending on the system. And it can be used to execute arbitrary commands if we can execute it and pass it to it arguments. In PHP, it happens something funny when we pass arguments using the url query string, for example: This will load the array ["abc", "abc"] of arguments,

**Expected:** http://example.com/pearcmd.php?abc+abc

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `web/web-tohwedding/solution/README.md`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/web/web-tohwedding/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

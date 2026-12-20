# External Variable Modification

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5656CDAABA521F94`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: External Variable Modification/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/External%20Variable%20Modification/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Unknown
**Difficulty:** 

## Description

Methodology Overwriting Critical Variables Poisoning File Inclusion Global Variable Injection Remediations References

## Concept

Methodology Overwriting Critical Variables Poisoning File Inclusion Global Variable Injection Remediations References

## Objective

Reproduce the documented solution for External Variable Modification and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Overwriting Critical Variables
- Overwriting Critical Variables (command 2)
- Poisoning File Inclusion
- Poisoning File Inclusion (command 2)

## Tools

file

## Phases

### analysis: Overwriting Critical Variables

If extract() is used in a script that relies on specific variables, an attacker can manipulate them. Exploitation: In this example, the use of extract($_GET) allow an attacker to set the $authenticated variable to true:

### analysis: Overwriting Critical Variables (command 2)

If extract() is used in a script that relies on specific variables, an attacker can manipulate them. Exploitation: In this example, the use of extract($_GET) allow an attacker to set the $authenticated variable to true:

```bash
http://example.com/vuln.php?authenticated=true
http://example.com/vuln.php?authenticated=1
```

### analysis: Poisoning File Inclusion

If extract() is combined with file inclusion, attackers can control file paths. Exploitation:

### analysis: Poisoning File Inclusion (command 2)

If extract() is combined with file inclusion, attackers can control file paths. Exploitation:

```bash
http://example.com/vuln.php?page=../../etc/passwd
```

### exploitation: Global Variable Injection

:warning: As of PHP 8.1.0, write access to the entire $GLOBALS array is no longer supported. Overwriting $GLOBALS when an application calls extract function on untrusted value: An attacker can manipulate global variables:

```php
extract($_GET);
```

### exploitation: Global Variable Injection (command 2)

:warning: As of PHP 8.1.0, write access to the entire $GLOBALS array is no longer supported. Overwriting $GLOBALS when an application calls extract function on untrusted value: An attacker can manipulate global variables:

```bash
http://example.com/vuln.php?GLOBALS[admin]=1
```

### analysis: Remediations

Use EXTR_SKIP to prevent overwriting:

```php
extract($_GET, EXTR_SKIP);
```

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `External Variable Modification/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/External%20Variable%20Modification/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# KnightCTF 2026 - Forensics: Database Credentials Theft

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5303F8F74ACE9179`
> Repository: umair-aziz025/CTF_WRITEUPS
> Original path: KnightCTF 2026/writeups/FORENSICS_Database_Credentials_Theft.md
> Source: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/KnightCTF%202026/writeups/FORENSICS_Database_Credentials_Theft.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** KnightCTF 2026
**Difficulty:** 

## Description

The attacker's ultimate goal was to access our database. During the post-exploitation phase, they managed to extract database credentials from the compromised system. Find the database username and password that were exposed. Flag Format: <REDACTED_FLAG>

## Concept

The attacker's ultimate goal was to access our database. During the post-exploitation phase, they managed to extract database credentials from the compromised system. Find the database username and password that were exposed. Flag Format: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for KnightCTF 2026 - Forensics: Database Credentials Theft and recover the flag.

## Prerequisites

- strings grep Author: MR. Umair Date: January 20, 2026 Competition: KnightCTF 2026

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2: Search for Database Credentials
- Step 3: Results
- Flag

## Tools

strings, file

## Phases

### analysis: Step 2: Search for Database Credentials

After exploiting the RCE vulnerability, attackers typically read wp-config.php to extract database credentials.

```bash
strings pcap3.pcapng | grep -iE 'DB_NAME|DB_USER|DB_PASSWORD|DB_HOST'
```

### analysis: Step 3: Results

Found WordPress database configuration:

```php
// Default template values
define( 'DB_NAME', 'database_name_here' );
define( 'DB_USER', 'username_here' );
define( 'DB_PASSWORD', 'password_here' );
define( 'DB_HOST', 'localhost' );

// Actual credentials exposed
define( 'DB_NAME', 'wordpress_db' );
define( 'DB_USER', 'wpuser' );
define( 'DB_PASSWORD', 'wp@user123' );
define( 'DB_HOST', 'localhost' );
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `umair-aziz025/CTF_WRITEUPS`
- Path: `KnightCTF 2026/writeups/FORENSICS_Database_Credentials_Theft.md`
- Commit: `6146a7dc24011d0b95b3d937eafbe2cd343c24d8`
- URL: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/KnightCTF%202026/writeups/FORENSICS_Database_Credentials_Theft.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

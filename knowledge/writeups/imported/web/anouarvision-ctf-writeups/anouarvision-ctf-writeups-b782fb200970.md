# Light or Dark?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-99BC627CF6B0FE78`
> Repository: AnouarVision/ctf-writeups
> Original path: Olicyber/OIC/Web Security/14 - LightOrDark/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/14%20-%20LightOrDark/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Unknown
**Difficulty:** 

## Description

A simple website that allows you to choose between light theme, dark theme and... nah, just these two. A site vulnerable to LFI with null byte injection. The flag is located in /flag.txt. Note: PHP version: 4

## Concept

The site allows you to select a theme via the GET parameter tema: The server dynamically includes a CSS file based on the passed value. This pattern is classically vulnerable to Local File Inclusion (LFI): if the parameter is not sanitized, an attacker can manipulate it to include arbitrary files from the server's filesystem. The hint about PHP version 4 is crucial: in PHP versions prior to 5.3.4, the include() function is vulnerable to Null Byte Injection (%00). By inserting a null byte at the end of the path, you truncate the string before any suffix added by the server (e.g., .css), thus bypassing the extension check.

## Objective

Reproduce the documented solution for Light or Dark? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Vulnerability Analysis
- Step 2 — LFI Verification with Path Traversal
- Step 2 — LFI Verification with Path Traversal (command 2)
- Step 3 — Flag Extraction

## Tools

curl, strings, file

## Phases

### analysis: Step 1 — Vulnerability Analysis

The site allows you to select a theme via the GET parameter tema: The server dynamically includes a CSS file based on the passed value. This pattern is classically vulnerable to Local File Inclusion (LFI): if the parameter is not sanitized, an attacker can manipulate it to include arbitrary files from the server's filesystem. The hint about PHP version 4 is crucial: in PHP versions prior to 5.3.4, the include() function is vulnerable to Null Byte Injection (%00). By inserting a null byte at the

Documented artifact:
http://lightdark.challs.olicyber.it/index.php?tema=dark

### analysis: Step 2 — LFI Verification with Path Traversal

We try to traverse up the root directory with .../ sequences to bypass naive filters that remove ../: The null byte (%00) truncates the string: the server includes /flag.txt ignoring the .css suffix. The flag is injected directly into the block of the HTML page:

```bash
curl -s 'http://lightdark.challs.olicyber.it/index.php?tema=.../.../.../.../.../flag.txt%00.css'
```

### analysis: Step 2 — LFI Verification with Path Traversal (command 2)

We try to traverse up the root directory with .../ sequences to bypass naive filters that remove ../: The null byte (%00) truncates the string: the server includes /flag.txt ignoring the .css suffix. The flag is injected directly into the block of the HTML page:

Documented artifact:

    flag{...}

### flag_recovery: Step 3 — Flag Extraction

Output:

```bash
curl -s 'http://lightdark.challs.olicyber.it/index.php?tema=.../.../.../.../.../flag.txt%00.css' \
  | grep -oiP 'flag\{[^}]+\}'
```

### flag_recovery: Step 3 — Flag Extraction (command 2)

Output:

Documented artifact:
flag{...}

### analysis: Why does the Null Byte work?

In PHP < 5.3.4, C strings terminate at the first \0 byte. If the server constructs the path like this: The value ../flag.txt%00.css is internally interpreted as ../flag.txt because the null byte truncates the string before .css.

```php
include("themes/" . $_GET['tema'] . ".css");
```

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `Olicyber/OIC/Web Security/14 - LightOrDark/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/14%20-%20LightOrDark/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

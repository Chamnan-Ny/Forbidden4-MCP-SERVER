# crypto 100 notesy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-01C802F83C3A827F`
> Repository: p4-team/ctf
> Original path: 2015-09-16-csaw/crypto_100_notesy/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-09-16-csaw/crypto_100_notesy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** 2015 09 16 CSAW
**Difficulty:** 

## Description

http://{target_ip}/ The flag is not in the <REDACTED_FLAG>

## Concept

http://{target_ip}/ The flag is not in the <REDACTED_FLAG>

## Objective

Reproduce the documented solution for crypto 100 notesy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL Version
- ENG Version

## Phases

### analysis: PL Version

for ENG version scroll down Pod wskazanym adresem znajduje się strona z textboxem, który szyfruje wpisany text. Strona robiła zapytanie GET do skryptu encrypt.php, który jako parametr m przyjmował wiadomość do zaszyfrowania. Placeholder w tekst boksie brzmiał Give me like a note dude, javascript odmawiał szyfrowania wiadomości krótszych niż 5 znaków. Próbowaliśmy na prawdę różnych rzeczy, wysyłania wiadomości bardzo krótkich i bardzo długich. Już wiecie co jest flagą? My też nie wiedzieliśmy jak

**Expected:** ABCDEFGHIJKLMNOPQRSTUVWXYZ
UNHMAQWZIDYPRCJKBGVSLOETXF

### analysis: ENG Version

We are given a link to a web page with a textbox which encrypts entered messages. The page was making a GET request to a php script encrypt.php, passing our message as parameter. Placeholder on the main site was Give me like a note dude, javascript refuses to encrypt messages shorter than 5 characters. We have tried wide range of various attempts: sending short messages directly to php script, really long messages, but nothing succeeded. Do you already know now what the flag is? We didn't for ab

**Expected:** ABCDEFGHIJKLMNOPQRSTUVWXYZ
UNHMAQWZIDYPRCJKBGVSLOETXF

## Source

- Repository: `p4-team/ctf`
- Path: `2015-09-16-csaw/crypto_100_notesy/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-09-16-csaw/crypto_100_notesy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

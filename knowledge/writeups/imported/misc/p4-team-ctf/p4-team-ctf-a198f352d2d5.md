# recon 100 alexander taylor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-939D14413A8E2FE9`
> Repository: p4-team/ctf
> Original path: 2015-09-16-csaw/recon_100_alexander_taylor/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-09-16-csaw/recon_100_alexander_taylor/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2015 09 16 CSAW
**Difficulty:** 

## Description

for ENG version scroll down Dostajemy link od którego możemy wystartować http://fuzyll.com/csaw2015/start Pod linkiem jest pierwsza zagadka: CSAW 2015 FUZYLL RECON PART 1 OF ?: Oh, good, you can use HTTP! The next part is at /csaw2015/. Odszukujemy informacje o uczelni Alexandra Taylora na podstawie jego profilu na linkedin i jest to University of South Florida. Sprawdzamy jak nazywa się klub komputerowy tej uczelni i URL jego strony zaczyna sie od wcsc Przechodzimy więc do http://fuzyll.com/csaw2015/wcsc i dostajemy kolejną zagadkę: CSAW 2015 FUZYLL RECON PART 2 OF ?: TmljZSB3b3JrISBUaGUgbmV4dCBwYXJ0IGlzIGF0IC9jc2F3MjAxNS88bXkgc3VwZXIgc21hc2ggYnJvdGhlcnMgbWFpbj4uCg== Już na pierwszy rzut ok

## Concept

for ENG version scroll down Dostajemy link od którego możemy wystartować http://fuzyll.com/csaw2015/start Pod linkiem jest pierwsza zagadka: CSAW 2015 FUZYLL RECON PART 1 OF ?: Oh, good, you can use HTTP! The next part is at /csaw2015/. Odszukujemy informacje o uczelni Alexandra Taylora na podstawie jego profilu na linkedin i jest to University of South Florida. Sprawdzamy jak nazywa się klub komputerowy tej uczelni i URL jego strony zaczyna sie od wcsc Przechodzimy więc do http://fuzyll.com/csaw2015/wcsc i dostajemy kolejną zagadkę: CSAW 2015 FUZYLL RECON PART 2 OF ?: TmljZSB3b3JrISBUaGUgbmV4dCBwYXJ0IGlzIGF0IC9jc2F3MjAxNS88bXkgc3VwZXIgc21hc2ggYnJvdGhlcnMgbWFpbj4uCg== Już na pierwszy rzut ok

## Objective

Reproduce the documented solution for recon 100 alexander taylor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL Version
- ENG Version

## Tools

file

## Phases

### analysis: PL Version

for ENG version scroll down Dostajemy link od którego możemy wystartować http://fuzyll.com/csaw2015/start Pod linkiem jest pierwsza zagadka: CSAW 2015 FUZYLL RECON PART 1 OF ?: Oh, good, you can use HTTP! The next part is at /csaw2015/. Odszukujemy informacje o uczelni Alexandra Taylora na podstawie jego profilu na linkedin i jest to University of South Florida. Sprawdzamy jak nazywa się klub komputerowy tej uczelni i URL jego strony zaczyna sie od wcsc Przechodzimy więc do http://fuzyll.com/csa

Documented artifact:
CSAW 2015 FUZYLL RECON PART 4 OF 5: Okay, okay. This isn't Engima, but the next location was "encrypted" with the JavaScript below: Pla$ja|p$wpkt$kj$}kqv$uqawp$mw>$+gwes6451+pla}[waa[ia[vkhhmj

var s = "THIS IS THE INPUT"
var c = ""
for (i = 0; i < s.length; i++) {
    c += String.fromCharCode((s[i]).charCodeAt(0) ^ 0x4);
}
console.log(c);

### analysis: ENG Version

We get a link to start with: http://fuzyll.com/csaw2015/start There we can find the first riddle: CSAW 2015 FUZYLL RECON PART 1 OF ?: Oh, good, you can use HTTP! The next part is at /csaw2015/. We check Alexander Taylor's university on his linkedin profile and we learn it's University of South Florida. We look for the computer club and its website address starts with wcsc. We go to http://fuzyll.com/csaw2015/wcsc where we get another riddle: CSAW 2015 FUZYLL RECON PART 2 OF ?: TmljZSB3b3JrISBUaG

Documented artifact:
CSAW 2015 FUZYLL RECON PART 4 OF 5: Okay, okay. This isn't Engima, but the next location was "encrypted" with the JavaScript below: Pla$ja|p$wpkt$kj$}kqv$uqawp$mw>$+gwes6451+pla}[waa[ia[vkhhmj

var s = "THIS IS THE INPUT"
var c = ""
for (i = 0; i < s.length; i++) {
    c += String.fromCharCode((s[i]).charCodeAt(0) ^ 0x4);
}
console.log(c);

**Expected:** gives us another riddle: Nice work! The next part is at /csaw2015/.

## Source

- Repository: `p4-team/ctf`
- Path: `2015-09-16-csaw/recon_100_alexander_taylor/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-09-16-csaw/recon_100_alexander_taylor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

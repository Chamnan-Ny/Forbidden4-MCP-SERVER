# Insp3ct0r

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E912CF4D7CFCC11`
> Repository: patorsiang/ctf-writeups
> Original path: practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/insp3ct0r/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/insp3ct0r/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** CyLab Academy / picoCTF (picoCTF 2019, by zaratec/danny)
**Difficulty:** 

## Description

Kishor Balan tipped us off that the following code may need inspection: http://fickle-tempest.picoctf.net:56245/ The flag is split into thirds and hidden in comments across the three files the page ships to the browser.

## Concept

Kishor Balan tipped us off that the following code may need inspection: http://fickle-tempest.picoctf.net:56245/ The flag is split into thirds and hidden in comments across the three files the page ships to the browser.

## Objective

Reproduce the documented solution for Insp3ct0r and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution Walkthrough
- Commands Or Script
- Commands Or Script (command 2)
- Flag

## Tools

curl, python, file, git

## Phases

### exploitation: Solution Walkthrough

Browser route (what was actually done): 1. Right-click → View Page Source (or Ctrl/Cmd+U) on the landing page: 2. DevTools → Sources, open mycss.css: /* You need CSS to make pretty pages. Here's part 2/3 of the flag: t3ct1ve_0r_ju5t */ 3. Same panel, myjs.js: /* Javascript sure is neat. Anyways part 3/3 of the flag: _lucky?302945a7} */ 4. Concatenate in 1/3, 2/3, 3/3 order. Terminal route — faster, scriptable, no clicking:

```bash
curl -s http://host:port/           | grep -i 'flag'
curl -s http://host:port/mycss.css  | grep -i 'flag'
curl -s http://host:port/myjs.js    | grep -i 'flag'
```

### analysis: Commands Or Script

solve.py generalises the recon step rather than hardcoding this challenge: fetch a page, discover every and , fetch those too, and extract the comments from each according to its file type. Stdlib only (urllib, html.parser, re) so it runs anywhere. test_recon.py — 14 tests. The picoCTF instance is gone, so rather than mocking, the tests reproduce the challenge's shape as a local fixture and serve it over real HTTP from a throwaway ThreadingHTTPServer on an ephemeral port: That choice is delibera

```bash
python3 solve.py http://host:port/    # harvest a live target
python3 solve.py                      # replay the pinned capture
```

**Expected:** FLAG: <REDACTED_FLAG>

### analysis: Commands Or Script (command 2)

solve.py generalises the recon step rather than hardcoding this challenge: fetch a page, discover every and , fetch those too, and extract the comments from each according to its file type. Stdlib only (urllib, html.parser, re) so it runs anywhere. test_recon.py — 14 tests. The picoCTF instance is gone, so rather than mocking, the tests reproduce the challenge's shape as a local fixture and serve it over real HTTP from a throwaway ThreadingHTTPServer on an ephemeral port: That choice is delibera

```bash
python3 test_recon.py    # or: pytest test_recon.py
```

**Expected:** FLAG: <REDACTED_FLAG>

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- Client-side is not secret. Anything shipped to a browser — markup,
- This is how real credentials leak. API keys hardcoded in frontend
- Enumerate assets, don't just read the page. The HTML is one of
- Elements ≠ view-source. Live DOM after JS versus the bytes the
- Other cheap first checks on a beginner web target: robots.txt,

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/insp3ct0r/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/insp3ct0r/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# web smartcat0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3128301B62E5937F`
> Repository: p4-team/ctf
> Original path: 2016-03-18-insomnihack-final/web_smartcat0/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-18-insomnihack-final/web_smartcat0/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2016 03 18 Insomnihack Final
**Difficulty:** 

## Description

ENG PL We get a webpage where we can input an IP address and the page will ping it and show us the results. The task was very similar to the one from teaser (https://github.com/p4-team/ctf/tree/master/2016-01-16-insomnihack/web_100_smartcat#eng-version), but this time ; was not blacklisted. Therefore we only had to put as input And this way we could get remote code execution. We used find to look for the flag and then we simply used cat to read it. PL version Dostajemy stronę internetową na której możemy podać adres IP do pingowania a następnie dostaniemy wyniki pinga. Zadanie jest bardzo podobne do tego z teasera (https://github.com/p4-team/ctf/tree/master/2016-01-16-insomnihack/web_100_sma

## Concept

ENG PL We get a webpage where we can input an IP address and the page will ping it and show us the results. The task was very similar to the one from teaser (https://github.com/p4-team/ctf/tree/master/2016-01-16-insomnihack/web_100_smartcat#eng-version), but this time ; was not blacklisted. Therefore we only had to put as input And this way we could get remote code execution. We used find to look for the flag and then we simply used cat to read it. PL version Dostajemy stronę internetową na której możemy podać adres IP do pingowania a następnie dostaniemy wyniki pinga. Zadanie jest bardzo podobne do tego z teasera (https://github.com/p4-team/ctf/tree/master/2016-01-16-insomnihack/web_100_sma

## Objective

Reproduce the documented solution for web smartcat0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- smartcat0 (web)

## Phases

### analysis: smartcat0 (web)

ENG PL We get a webpage where we can input an IP address and the page will ping it and show us the results. The task was very similar to the one from teaser (https://github.com/p4-team/ctf/tree/master/2016-01-16-insomnihack/web_100_smartcat#eng-version), but this time ; was not blacklisted. Therefore we only had to put as input And this way we could get remote code execution. We used find to look for the flag and then we simply used cat to read it. PL version Dostajemy stronę internetową na któr

**Expected:** 127.0.0.1;command
...
127.0.0.1;command

## Source

- Repository: `p4-team/ctf`
- Path: `2016-03-18-insomnihack-final/web_smartcat0/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-18-insomnihack-final/web_smartcat0/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

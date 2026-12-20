# Sheriff's Poster Generator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F261957864A83AA5`
> Repository: sas-k1/ShaastraCTF-2026-Writeups
> Original path: Web/Finals/Sheriff's Poster Generator/solution.md
> Source: https://github.com/sas-k1/ShaastraCTF-2026-Writeups/blob/c83abbd18cb25454034d07b154e9591e37d5cf9f/Web/Finals/Sheriff's%20Poster%20Generator/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

The given website takes a text input and returns the wanted poster as an image with the text on it. this gives us an image in which the word HACKER is bold and underlined. Now, we know HTML is being rendered, but we need to know what engine is running on the backend to understand its specific capabilities and vulnerabilities. We can use JavaScript to print the browser's "User-Agent" directly onto the poster. Since we can't see the console logs, we use document.write to make the info visible in the image itself. The server is using wkhtmltoimage. This specific tool acts like a web browser and is known to be vulnerable to SSRF (Server-Side Request Forgery) if not properly configured, allowing it to access local network resources. And accessing the /admin endpoint via browser gives us a hint about the /vault endpoint. trying to access /vault reveals that it is only accessible to internal se

## Concept

The given website takes a text input and returns the wanted poster as an image with the text on it. this gives us an image in which the word HACKER is bold and underlined. Now, we know HTML is being rendered, but we need to know what engine is running on the backend to understand its specific capabilities and vulnerabilities. We can use JavaScript to print the browser's "User-Agent" directly onto the poster. Since we can't see the console logs, we use document.write to make the info visible in the image itself. The server is using wkhtmltoimage. This specific tool acts like a web browser and is known to be vulnerable to SSRF (Server-Side Request Forgery) if not properly configured, allowing it to access local network resources. And accessing the /admin endpoint via browser gives us a hint about the /vault endpoint. trying to access /vault reveals that it is only accessible to internal se

## Objective

Reproduce the documented solution for Sheriff's Poster Generator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
HACKER

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
document.write(navigator.userAgent);

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:

## Source

- Repository: `sas-k1/ShaastraCTF-2026-Writeups`
- Path: `Web/Finals/Sheriff's Poster Generator/solution.md`
- Commit: `c83abbd18cb25454034d07b154e9591e37d5cf9f`
- URL: https://github.com/sas-k1/ShaastraCTF-2026-Writeups/blob/c83abbd18cb25454034d07b154e9591e37d5cf9f/Web/Finals/Sheriff's%20Poster%20Generator/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

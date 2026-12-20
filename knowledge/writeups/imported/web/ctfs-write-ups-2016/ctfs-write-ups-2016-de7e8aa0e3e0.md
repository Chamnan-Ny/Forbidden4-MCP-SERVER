# Pwn2Win CTF 2016: Bathing and Grooming

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4751517279202F77`
> Repository: ctfs/write-ups-2016
> Original path: pwn2win-ctf-2016/web/bathing-and-grooming-400/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/pwn2win-ctf-2016/web/bathing-and-grooming-400/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Pwn 2 Win CTF 2016
**Difficulty:** 

## Description

The website contains a SQL injection flaw in /contact/procedure that is fairly easy to be found and exploited. The flaw is present in the "Pet's code" field, which should normally receive a number, but its type can be easily changed to "text" using the web browser's inspect element feature. However, there are several limits in place which make it difficult to download the entire list of names: A mean rate of 3 HTTP requests per minute per IP address is allowed. The form uses reCAPTCHA. Output is truncated to max 32 chars. By computing the MD5 server-side, we can get around these limits. However, the server runs SQLite, which has no native MD5 function. Thus, we have to implement MD5 ourselve

## Concept

The website contains a SQL injection flaw in /contact/procedure that is fairly easy to be found and exploited. The flaw is present in the "Pet's code" field, which should normally receive a number, but its type can be easily changed to "text" using the web browser's inspect element feature. However, there are several limits in place which make it difficult to download the entire list of names: A mean rate of 3 HTTP requests per minute per IP address is allowed. The form uses reCAPTCHA. Output is truncated to max 32 chars. By computing the MD5 server-side, we can get around these limits. However, the server runs SQLite, which has no native MD5 function. Thus, we have to implement MD5 ourselve

## Objective

Reproduce the documented solution for Pwn2Win CTF 2016: Bathing and Grooming and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, strings, file, john

## Phases

### analysis: Write-up

The website contains a SQL injection flaw in /contact/procedure that is fairly easy to be found and exploited. The flaw is present in the "Pet's code" field, which should normally receive a number, but its type can be easily changed to "text" using the web browser's inspect element feature. However, there are several limits in place which make it difficult to download the entire list of names: A mean rate of 3 HTTP requests per minute per IP address is allowed. The form uses reCAPTCHA. Output is

**Expected:** sudo -H python -m pip install pyperclip

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `pwn2win-ctf-2016/web/bathing-and-grooming-400/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/pwn2win-ctf-2016/web/bathing-and-grooming-400/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

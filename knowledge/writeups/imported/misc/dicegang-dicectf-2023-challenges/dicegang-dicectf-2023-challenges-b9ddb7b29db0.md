# geminiblog

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-333677A20857D935`
> Repository: DiceGang/dicectf-2023-challenges
> Original path: misc/geminiblog/SOLUTION.md
> Source: https://github.com/DiceGang/dicectf-2023-challenges/blob/938afcc0a09a2bebedd5d1c18d13b363ff1d54c7/misc/geminiblog/SOLUTION.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Dicectf 2023 Challenges
**Difficulty:** 

## Description

Tl;dr bash argument injection when invoking openssl s_client allows you to smuggle memcached command via SNI furthermore, $IFS is re-defined in lib.sh to be "&=", and is never restored This allows us to inject arbitrary arguments to openssl s_client by having & or = in our host param. e.g. gemini://blah=-debug The -debug flag lets us read the full connection hexdump, so if we are able to send a command to memcached, like get flag, we can read the response! s_client communicates over TLS, so how can we send plaintext data to memcached? The -servername flag lets us send an SNI header, which is in plaintext. However, we can't easily smuggle newlines, because we can't get them in the URL in the first place... so, how do we issue commands? Turns out, the bytes immediately following the SNI value are null bytes, and when memcached sees a null byte, it will stop reading the command :) so we luc

## Concept

Tl;dr bash argument injection when invoking openssl s_client allows you to smuggle memcached command via SNI furthermore, $IFS is re-defined in lib.sh to be "&=", and is never restored This allows us to inject arbitrary arguments to openssl s_client by having & or = in our host param. e.g. gemini://blah=-debug The -debug flag lets us read the full connection hexdump, so if we are able to send a command to memcached, like get flag, we can read the response! s_client communicates over TLS, so how can we send plaintext data to memcached? The -servername flag lets us send an SNI header, which is in plaintext. However, we can't easily smuggle newlines, because we can't get them in the URL in the first place... so, how do we issue commands? Turns out, the bytes immediately following the SNI value are null bytes, and when memcached sees a null byte, it will stop reading the command :) so we luc

## Objective

Reproduce the documented solution for geminiblog and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

openssl

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
RESP=$(
      echo "$parsed_url" | timeout 5s openssl s_client -quiet -connect $host:$port 2>/dev/null
    )

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
gemini://blah=-servername=get flag  =-debug=-connect=127.0.0.1:11211

## Source

- Repository: `DiceGang/dicectf-2023-challenges`
- Path: `misc/geminiblog/SOLUTION.md`
- Commit: `938afcc0a09a2bebedd5d1c18d13b363ff1d54c7`
- URL: https://github.com/DiceGang/dicectf-2023-challenges/blob/938afcc0a09a2bebedd5d1c18d13b363ff1d54c7/misc/geminiblog/SOLUTION.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

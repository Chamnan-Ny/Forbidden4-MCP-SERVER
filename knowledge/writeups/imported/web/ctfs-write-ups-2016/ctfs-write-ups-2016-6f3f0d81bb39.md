# IceCTF-2016 : toke-45

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3EBE137FF2150F6`
> Repository: ctfs/write-ups-2016
> Original path: icectf-2016/web/toke-45/readme.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/web/toke-45/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** IceCTF 2016
**Difficulty:** 

## Description

The use of the word toke hints the challenge may refer to tokens used in web authentication. By creating an user and logging it, use browser developer tools to record the post requests being sent. In the response header of the HTTP response should be Set-Cookie: jwt_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJmbGFnIjoiSWNlQ1RGe2pXN190MEszbnNfNFJlX25PX3AxNENFX2ZPUl81M0NyRTdTfSIsInVzZXIiOiJhemEifQ.Zfl286kFvhPrNJG-dtoTjbPU7OxlUdTW_XKEL679uU0;. JWT stands for JSON Web Tokens, which are comprised of a base64 encoded hash algorithms, a payload which is base64 encoded content, then finally a signature, a hashed concatenation of the header and payload. Taking the web token collected from the POST

## Concept

The use of the word toke hints the challenge may refer to tokens used in web authentication. By creating an user and logging it, use browser developer tools to record the post requests being sent. In the response header of the HTTP response should be Set-Cookie: jwt_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJmbGFnIjoiSWNlQ1RGe2pXN190MEszbnNfNFJlX25PX3AxNENFX2ZPUl81M0NyRTdTfSIsInVzZXIiOiJhemEifQ.Zfl286kFvhPrNJG-dtoTjbPU7OxlUdTW_XKEL679uU0;. JWT stands for JSON Web Tokens, which are comprised of a base64 encoded hash algorithms, a payload which is base64 encoded content, then finally a signature, a hashed concatenation of the header and payload. Taking the web token collected from the POST

## Objective

Reproduce the documented solution for IceCTF-2016 : toke-45 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Phases

### analysis: Writeup

The use of the word toke hints the challenge may refer to tokens used in web authentication. By creating an user and logging it, use browser developer tools to record the post requests being sent. In the response header of the HTTP response should be Set-Cookie: jwt_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJmbGFnIjoiSWNlQ1RGe2pXN190MEszbnNfNFJlX25PX3AxNENFX2ZPUl81M0NyRTdTfSIsInVzZXIiOiJhemEifQ.Zfl286kFvhPrNJG-dtoTjbPU7OxlUdTW_XKEL679uU0;. JWT stands for JSON Web Tokens, which are comprised o

**Expected:** outputs {"alg":"HS256","typ":"JWT"}.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `icectf-2016/web/toke-45/readme.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/web/toke-45/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

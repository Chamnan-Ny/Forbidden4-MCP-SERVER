# rabbit-store room walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F8EF07E99F582C7`
> Repository: AkewakBiru/THM-writeups
> Original path: rabbit-store/README.md
> Source: https://github.com/AkewakBiru/THM-writeups/blob/365a705f400cc1ad42f549767e927aa8839f2eee/rabbit-store/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for rabbit-store room walkthrough.

## Concept

Public write-up for rabbit-store room walkthrough.

## Objective

Reproduce the documented solution for rabbit-store room walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** {"email":"admin2@cloudsite.thm2","subscription":"inactive","iat":1740473871,"exp":1740477471}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** POST /api/register

{"email":"admin2@cloudsite.thm2","subscription":"active","password":"pass"}

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
go run main.go # change the token to a valid JWT first
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
POST /api/docs

{
	"url": "http://localhost:3000/api/docs"
}

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
{
  "error": "username parameter is required"
}

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
Sorry, val, our chatbot server is currently under development.

## Source

- Repository: `AkewakBiru/THM-writeups`
- Path: `rabbit-store/README.md`
- Commit: `365a705f400cc1ad42f549767e927aa8839f2eee`
- URL: https://github.com/AkewakBiru/THM-writeups/blob/365a705f400cc1ad42f549767e927aa8839f2eee/rabbit-store/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

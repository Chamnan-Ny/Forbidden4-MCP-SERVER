# API Usage

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E39CA1BD263E5F93`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/GlacierCTF/2022/web/RCE-as-a-Service-1/api_usage.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/GlacierCTF/2022/web/RCE-as-a-Service-1/api_usage.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

(Thanks a lot, https://stackoverflow.com/a/18739120)

## Concept

(Thanks a lot, https://stackoverflow.com/a/18739120)

## Objective

Reproduce the documented solution for API Usage and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ROT13 yo shit!

## Tools

curl

## Phases

### analysis: ROT13 yo shit!

(Thanks a lot, https://stackoverflow.com/a/18739120)

```bash
curl --request POST \
--url http://localhost:8001/rce \
--header 'Content-Type: application/json' \
--data '{
"Data": ["hello", "crypto", "lena"],
"Query": "(data) => data.Select(d => !string.IsNullOrEmpty(d) ? new string (d.ToCharArray().Select(s =>  { return (char)(( s >= 97 && s  122 ) ? s - 13 : s + 13) : ( s >= 65 && s  90 ? s - 13 : s + 13) : s )); }).ToArray() ) : d)"
}'
```

### analysis: ROT13 yo shit!

(Thanks a lot, https://stackoverflow.com/a/18739120)

```bash
curl --request POST \
--url http://localhost:8002/rce \
--header 'Content-Type: application/json' \
--data '{
"Data": ["hello", "crypto", "lena"],
"Query": "(data) => data.Select(d => !string.IsNullOrEmpty(d) ? new string (d.ToCharArray().Select(s =>  { return (char)(( s >= 97 && s  122 ) ? s - 13 : s + 13) : ( s >= 65 && s  90 ? s - 13 : s + 13) : s )); }).ToArray() ) : d)"
}'
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/GlacierCTF/2022/web/RCE-as-a-Service-1/api_usage.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/GlacierCTF/2022/web/RCE-as-a-Service-1/api_usage.md
- Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/GlacierCTF/2022/web/RCE-as-a-Service-2/api_usage.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

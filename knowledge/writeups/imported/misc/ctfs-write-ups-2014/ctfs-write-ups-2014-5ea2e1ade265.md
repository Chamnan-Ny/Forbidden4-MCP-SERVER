# D-CTF 2014: Misc 100 – SE FTW

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-30EDC6662FDCF246`
> Repository: ctfs/write-ups-2014
> Original path: d-ctf-2014/misc-100/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/d-ctf-2014/misc-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** D CTF 2014
**Difficulty:** 

## Description

Since the hint consists of hexadecimal digits only, let’s try to decode it: /r/netsec is a subreddit where information security news is discussed. In its sidebar contains a bunch of links, including this one: /r/SocialEngineering - Free Candy The flag is free candy.

## Concept

Since the hint consists of hexadecimal digits only, let’s try to decode it: /r/netsec is a subreddit where information security news is discussed. In its sidebar contains a bunch of links, including this one: /r/SocialEngineering - Free Candy The flag is free candy.

## Objective

Reproduce the documented solution for D-CTF 2014: Misc 100 – SE FTW and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

Since the hint consists of hexadecimal digits only, let’s try to decode it: /r/netsec is a subreddit where information security news is discussed. In its sidebar contains a bunch of links, including this one: /r/SocialEngineering - Free Candy The flag is free candy.

```bash
xxd -r -p <<< 2f722f6e6574736563
/r/netsec
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `d-ctf-2014/misc-100/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/d-ctf-2014/misc-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

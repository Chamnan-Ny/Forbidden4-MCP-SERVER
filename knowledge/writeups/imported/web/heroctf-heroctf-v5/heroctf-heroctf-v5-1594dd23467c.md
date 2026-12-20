# Best Schools

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C076103DB7A57A48`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Web/Best_Schools/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Web/Best_Schools/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

An anonymous company has decided to publish a ranking of the best schools, and it is based on the number of clicks on a button! Make sure you get the 'Flag CyberSecurity School' in first place and you'll get your reward! Format : <REDACTED_FLAG> Author : Worty

## Concept

An anonymous company has decided to publish a ranking of the best schools, and it is based on the number of clicks on a button! Make sure you get the 'Flag CyberSecurity School' in first place and you'll get your reward! Format : <REDACTED_FLAG> Author : Worty

## Objective

Reproduce the documented solution for Best Schools and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up

## Phases

### analysis: Write Up

This challenge is about graphql and how it works. In fact, we can't submit more than one request per minute to vote for a school, so it is basically impossible to reach 1337 votes for the school in one hour. Here players have to use graphql batching to send more than one graphql request in one HTTP request : We can send approximately 900 graphql requests in one http request (else we reach the HTTP payload max size), so we repeat this two times and we get the flag !

Documented artifact:
[
    {
        "query":"..."
    },{
        "query":"..."
    }
    ,{
        "query":"..."
    }
    ,{
        "query":"..."
    }
    ...
]

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Web/Best_Schools/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Web/Best_Schools/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

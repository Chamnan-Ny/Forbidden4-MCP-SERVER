# Qiwi CTF 2014: Milk Road

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3F3268D3912DB60`
> Repository: ctfs/write-ups-2014
> Original path: qiwi-ctf-2014/milk-road/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/qiwi-ctf-2014/milk-road/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Qiwi CTF 2014
**Difficulty:** 

## Description

The URL in the description points to a web shop where you can register, log in, and buy items. The /robots.txt file reveals: Sure enough, contains an open directory listing with six HTML templates. Let’s download them: The templates are available in the templates folder within this repository. It looks like shop.html contains some conditional logic to display the flag: https://qiwictf2014.ru:16443/templates/ https://qiwictf2014.ru:16443/templates/ (TODO)

## Concept

The URL in the description points to a web shop where you can register, log in, and buy items. The /robots.txt file reveals: Sure enough, contains an open directory listing with six HTML templates. Let’s download them: The templates are available in the templates folder within this repository. It looks like shop.html contains some conditional logic to display the flag: https://qiwictf2014.ru:16443/templates/ https://qiwictf2014.ru:16443/templates/ (TODO)

## Objective

Reproduce the documented solution for Qiwi CTF 2014: Milk Road and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

wget, file

## Phases

### analysis: Write-up

The URL in the description points to a web shop where you can register, log in, and buy items. The /robots.txt file reveals: Sure enough, contains an open directory listing with six HTML templates. Let’s download them: The templates are available in the templates folder within this repository. It looks like shop.html contains some conditional logic to display the flag: https://qiwictf2014.ru:16443/templates/ https://qiwictf2014.ru:16443/templates/ (TODO)

```bash
wget -r https://qiwictf2014.ru:16443/templates/
```

**Expected:** User-agent: *
Disallow: /templates/
...
{% if flag %}
{{ flag }}
{% else %}

$2048

{% endif %}

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `qiwi-ctf-2014/milk-road/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/qiwi-ctf-2014/milk-road/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

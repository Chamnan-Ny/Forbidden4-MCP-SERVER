# Rick Roll

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7C47B88D46D936F4`
> Repository: siunam321/CTF-Writeups
> Original path: RITSEC-CTF-2023/Web/Rick-Roll/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Web/Rick-Roll/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** RITSEC CTF 2023
**Difficulty:** 

## Description

I mean, do I need to say more? https://rickroll-web.challenges.ctf.ritsec.club/ NOTE: You will need to combine 5 parts of the flag together NOTE: Each part of the flag is used only once

## Concept

I mean, do I need to say more? https://rickroll-web.challenges.ctf.ritsec.club/ NOTE: You will need to combine 5 parts of the flag together NOTE: Each part of the flag is used only once

## Objective

Reproduce the documented solution for Rick Roll and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

curl, file

## Phases

### flag_recovery: Find the flag

Home page: When we go to /, it'll redirect us to /1.html. Let's view the source page: Nice rickroll. And we found the first part of the flag! _TuRna30unD_ We can also see that in /1.html there's a CSS is loaded via element: 2.css We found 2 more parts! RS{/\/eveRG0nna_ _|3tY0|_|d0vvn Then, in 1.html, we also see that there's a "Don't Sign In" link: Again, view source page: Found the fourth one! _D3s3RTy0u} Next, we also see there's a 1.css CSS file: Found the last part of the flag! G1v3y0uuP Hen

**Expected:** [...]

[...]
Don't Sign In
[...]

...
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023)-[2023.04.01|13:53:12(HKT)]
└> curl https://rickroll-web.challenges.ctf.ritsec.club/2.css
[...]
Hey there you CTF solver, Good job on finding the actual challenge, so the task here is to find flags to complete the first half of the chorus of this song, and you
will find the flags around this entire web network in this format,/*[FLAG_PIECE]*/ Heres a piece to get started /*[RS{/\/eveRG0nna_]*/  find the next four parts of the famous chorus
[...]
.input button{
    [...]
    background-color: [_|3tY0|_|d0vvn] var(--primary-color);
    [...]
}
[...]
...
[...]

[...]

...
[...]
.btn{
    [...]
    border: /*[G1v3y0uuP]*/ none;
    [...]
}
[...]
.input button{
    [...]
    text-align: /*[_|3tY0|_|d0vvn_]*/center;
    [...]
}

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `RITSEC-CTF-2023/Web/Rick-Roll/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Web/Rick-Roll/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

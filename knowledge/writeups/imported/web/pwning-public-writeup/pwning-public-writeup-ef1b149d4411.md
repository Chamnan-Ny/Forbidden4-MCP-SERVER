# j2x2j

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1167F1E3CD7CC421`
> Repository: pwning/public-writeup
> Original path: twctf2019/j2x2j/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2019/j2x2j/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** Twctf 2019
**Difficulty:** 

## Description

j2x2j provides a website, http://j2x2j.chal.ctf.westerns.tokyo/ which allows for converting from JSON to XML and XML to JSON. Watching the network, it's clear that it does this server-side, which opens up the possibility for a fairly standard XXE. We first tried an extremely standard XXE payload, and were met with success: Input Output Ok, great, so let's go ahead and read the flag then: Input Output Hmmm... maybe the flag's not there, or maybe we're hitting some kind of parsing restriction? Ok, let's poke around a bit to figure out where the source probably is. We know from the response headers that the site is running under nginx, so let's read the nginx configuration: Input Output Output

## Concept

j2x2j provides a website, http://j2x2j.chal.ctf.westerns.tokyo/ which allows for converting from JSON to XML and XML to JSON. Watching the network, it's clear that it does this server-side, which opens up the possibility for a fairly standard XXE. We first tried an extremely standard XXE payload, and were met with success: Input Output Ok, great, so let's go ahead and read the flag then: Input Output Hmmm... maybe the flag's not there, or maybe we're hitting some kind of parsing restriction? Ok, let's poke around a bit to figure out where the source probably is. We know from the response headers that the site is running under nginx, so let's read the nginx configuration: Input Output Output

## Objective

Reproduce the documented solution for j2x2j and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Category: Web/Warmup
- Category: Web/Warmup (command 2)
- Category: Web/Warmup (command 3)

## Tools

file

## Phases

### analysis: Category: Web/Warmup

j2x2j provides a website, http://j2x2j.chal.ctf.westerns.tokyo/ which allows for converting from JSON to XML and XML to JSON. Watching the network, it's clear that it does this server-side, which opens up the possibility for a fairly standard XXE. We first tried an extremely standard XXE payload, and were met with success: Input Output Ok, great, so let's go ahead and read the flag then: Input Output Hmmm... maybe the flag's not there, or maybe we're hitting some kind of parsing restriction? Ok,

Documented artifact:

]>

    &xxe;
    mypass

**Expected:** failed to decode xml

### analysis: Category: Web/Warmup (command 2)

j2x2j provides a website, http://j2x2j.chal.ctf.westerns.tokyo/ which allows for converting from JSON to XML and XML to JSON. Watching the network, it's clear that it does this server-side, which opens up the possibility for a fairly standard XXE. We first tried an extremely standard XXE payload, and were met with success: Input Output Ok, great, so let's go ahead and read the flag then: Input Output Hmmm... maybe the flag's not there, or maybe we're hitting some kind of parsing restriction? Ok,

Documented artifact:
{
    "user": "root:x:0:0:root:\/root:\/bin\/bash\ndaemon:x:1:1:daemon:\/usr\/sbin:\/usr\/sbin\/nologin\nbin:x:2:2:bin:\/bin:\/usr\/sbin\/nologin\n...", // (clipped)
    "pass": "mypass"
}

**Expected:** failed to decode xml

### analysis: Category: Web/Warmup (command 3)

j2x2j provides a website, http://j2x2j.chal.ctf.westerns.tokyo/ which allows for converting from JSON to XML and XML to JSON. Watching the network, it's clear that it does this server-side, which opens up the possibility for a fairly standard XXE. We first tried an extremely standard XXE payload, and were met with success: Input Output Ok, great, so let's go ahead and read the flag then: Input Output Hmmm... maybe the flag's not there, or maybe we're hitting some kind of parsing restriction? Ok,

Documented artifact:

]>

    &xxe;
    mypass

**Expected:** failed to decode xml

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2019/j2x2j/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2019/j2x2j/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

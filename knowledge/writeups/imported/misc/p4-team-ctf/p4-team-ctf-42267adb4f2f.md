# misc 80

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A5D1F0AA38182604`
> Repository: p4-team/ctf
> Original path: 2016-02-20-internetwache/misc_80/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/misc_80/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2016 02 20 Internetwache
**Difficulty:** 

## Description

I tried to download the flag, but somehow received only 404 errors :( Hint: The last step is to look for flag pattern. ENG PL This task wsa more of stegano than misc. Pcap file contained a lot of requests to sites such as 12332abc.example.com. After collecting all of them, getting rid of all parts except of first, and hex-decoding them, we got: PL version Zadanie bardziej stegano niż misc. W pcapie było sporo żądań do stron w stylu 1232abe.example.com. Po zczytaniu ich wszystkich, zebraniu tylko pierwszych członów i odkodowaniu ich szesnastkowo, otrzymujemy:

## Concept

I tried to download the flag, but somehow received only 404 errors :( Hint: The last step is to look for flag pattern. ENG PL This task wsa more of stegano than misc. Pcap file contained a lot of requests to sites such as 12332abc.example.com. After collecting all of them, getting rid of all parts except of first, and hex-decoding them, we got: PL version Zadanie bardziej stegano niż misc. W pcapie było sporo żądań do stron w stylu 1232abe.example.com. Po zczytaniu ich wszystkich, zebraniu tylko pierwszych członów i odkodowaniu ich szesnastkowo, otrzymujemy:

## Objective

Reproduce the documented solution for misc 80 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 404 Flag not found (Misc, 80p)
- 404 Flag not found (Misc, 80p) (command 2)

## Tools

file

## Phases

### flag_recovery: 404 Flag not found (Misc, 80p)

I tried to download the flag, but somehow received only 404 errors :( Hint: The last step is to look for flag pattern. ENG PL This task wsa more of stegano than misc. Pcap file contained a lot of requests to sites such as 12332abc.example.com. After collecting all of them, getting rid of all parts except of first, and hex-decoding them, we got: PL version Zadanie bardziej stegano niż misc. W pcapie było sporo żądań do stron w stylu 1232abe.example.com. Po zczytaniu ich wszystkich, zebraniu tylko

Documented artifact:
In the end, it's all about flags.
Whether you win or lose doesn't matter.
{Ofc, winning is cooler
Did you find other flags?
Noboby finds other flags!
Superman is my hero.
_HERO!!!_
Help me my friend, I'm lost in my own mind.
Always, always, for ever alone.
Crying until I'm dying.
Kings never die.
So do I.
}!

### flag_recovery: 404 Flag not found (Misc, 80p) (command 2)

I tried to download the flag, but somehow received only 404 errors :( Hint: The last step is to look for flag pattern. ENG PL This task wsa more of stegano than misc. Pcap file contained a lot of requests to sites such as 12332abc.example.com. After collecting all of them, getting rid of all parts except of first, and hex-decoding them, we got: PL version Zadanie bardziej stegano niż misc. W pcapie było sporo żądań do stron w stylu 1232abe.example.com. Po zczytaniu ich wszystkich, zebraniu tylko

Documented artifact:
In the end, it's all about flags.
Whether you win or lose doesn't matter.
{Ofc, winning is cooler
Did you find other flags?
Noboby finds other flags!
Superman is my hero.
_HERO!!!_
Help me my friend, I'm lost in my own mind.
Always, always, for ever alone.
Crying until I'm dying.
Kings never die.
So do I.
}!

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-20-internetwache/misc_80/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/misc_80/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

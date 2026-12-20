# Ouija

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D58AB25BD97C650`
> Repository: siunam321/CTF-Writeups
> Original path: HackTheBoo/Reversing/Ouija/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Reversing/Ouija/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You've made contact with a spirit from beyond the grave! Unfortunately, they speak in an ancient tongue of flags, so you can't understand a word. You've enlisted a medium who can translate it, but they like to take their time... Difficulty: Easy Overall difficulty for me: Very easy In this challenge, we can download a file: It's an ELF 64-bit LSB pie executable!

## Concept

You've made contact with a spirit from beyond the grave! Unfortunately, they speak in an ancient tongue of flags, so you can't understand a word. You've enlisted a medium who can translate it, but they like to take their time... Difficulty: Easy Overall difficulty for me: Very easy In this challenge, we can download a file: It's an ELF 64-bit LSB pie executable!

## Objective

Reproduce the documented solution for Ouija and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- Find the flag

## Tools

strings, file, dcode

## Phases

### analysis: Background

You've made contact with a spirit from beyond the grave! Unfortunately, they speak in an ancient tongue of flags, so you can't understand a word. You've enlisted a medium who can translate it, but they like to take their time... Difficulty: Easy Overall difficulty for me: Very easy In this challenge, we can download a file: It's an ELF 64-bit LSB pie executable!

Documented artifact:
┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Ouija]
└─# unzip rev_ouija.zip         
Archive:  rev_ouija.zip
   creating: rev_ouija/
  inflating: rev_ouija/ouija

┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Ouija]
└─# file rev_ouija/ouija 
rev_ouija/ouija: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=2cace162c306a34dcfc4837d648d047e2ea339fe, for GNU/Linux 3.2.0, not stripped

### flag_recovery: Find the flag

Let's use strings to list all the strings in the executable! Oh! That looks like a flag, and it's being rotated?? For the sake of simplicity, I'll use a caesar cipher decoder from dcode.fr: We found the flag!

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ouija/rev_ouija]
└─# strings ouija
[...]
<REDACTED_FLAG>
Retrieving key.
     
 done!
Hmm, I don't like that one. Let's pick a new one.
Yes, 18 will do nicely.
Let's get ready to start. This might take a while!
This one's a lowercase letter
Wrapping it round...
This one's an uppercase letter!
We can leave this one alone.
Okay, let's write down this letter! This is a pretty complex operation, you might want to check back later.
You're still here?
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HackTheBoo/Reversing/Ouija/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Reversing/Ouija/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

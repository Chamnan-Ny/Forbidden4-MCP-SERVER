# catscii

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A348204E395CEAA2`
> Repository: siunam321/CTF-Writeups
> Original path: NahamCon-EU-CTF-2022/Warmups/catscii/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/NahamCon-EU-CTF-2022/Warmups/catscii/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** NahamCon EU CTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge difficulty: Easy

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge difficulty: Easy

## Objective

Reproduce the documented solution for catscii and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- Find The Flag

## Tools

file

## Phases

### analysis: Background

Author: @JohnHammond#6971 Do you know what the cat) command does in the Linux command-line? Download the files below. Attachments:

**Expected:** ┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/catscii]
└─# file catscii         
catscii: ASCII text

### flag_recovery: Find The Flag

In the challenge's background and the title, it's clear that we need to use Linux command cat to concatenate(read) the flag! Found it! Flag: <REDACTED_FLAG>

Documented artifact:
┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/catscii]
└─# cat catscii     

    ,_     _
    |\\_,-~/
    / _  _ |    ,--.
   (  @  @ )   / ,-'
    \  _T_/-._( (      Your `cat` found a flag! 
    /         `. \     This is what the standard flag format looks like...
   |         _  \ |    Submit these on the scoreboard for points!
    \ \ ,  /      |
     || |-_\__   /
    ((_/`(____,-'      <REDACTED_FLAG>

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `NahamCon-EU-CTF-2022/Warmups/catscii/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/NahamCon-EU-CTF-2022/Warmups/catscii/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

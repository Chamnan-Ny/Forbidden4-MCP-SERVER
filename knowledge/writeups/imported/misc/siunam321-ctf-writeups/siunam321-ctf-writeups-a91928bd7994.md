# pocket-monsters

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B7ECC662BA4F2A54`
> Repository: siunam321/CTF-Writeups
> Original path: BuckeyeCTF-2022/Misc/pocket-monsters/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Misc/pocket-monsters/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** BuckeyeCTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆ Something happened to my save and now my game won't run :sadge: all my precious Pokemon are gone :sob: please help... Flag format: buckeye(...) Author: gsemaj Difficulty: Medium

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆ Something happened to my save and now my game won't run :sadge: all my precious Pokemon are gone :sob: please help... Flag format: buckeye(...) Author: gsemaj Difficulty: Medium

## Objective

Reproduce the documented solution for pocket-monsters and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

python, file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: After some googling, this .sav extension is a Pokemon save file! Let's transfer this file to my Windows 10 virutal machine! Now, we can download a tool that allow us to modify the save file via PKHeX: In here, we can see a box that fills with lots of Pokemons. Let's dump them! Then, we can view the PKM database: In here, we can also create a data report: Hmm... The all of the pokemon's nickname looks like the flag! Flag: buckeye(90774-3mu1473-3m-411)

Documented artifact:
┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/pocket-monsters]
└─# python3 -m http.server 80     
Serving HTTP on 0.0.0.0 port 80 (http://0.0.0.0:80/) ...

PS C:\Users\Student\Desktop> Invoke-WebRequest -Uri http://{target_ip}/pocket-monsters.sav -OutFile .\pocket-monsters.sav

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/pocket-monsters]
└─# file pocket-monsters.sav         
pocket-monsters.sav: data

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `BuckeyeCTF-2022/Misc/pocket-monsters/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Misc/pocket-monsters/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

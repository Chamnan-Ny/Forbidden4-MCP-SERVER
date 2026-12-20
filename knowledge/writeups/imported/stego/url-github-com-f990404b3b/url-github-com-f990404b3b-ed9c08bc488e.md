# TagYoureIt.md

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A0F1734849A20288`
> Repository: url/github-com-f990404b3b
> Original path: https://github.com/cieran/writeups/blob/main/DawgCTF/audio-radio/TagYoureIt.md
> Source: https://github.com/cieran/writeups/blob/main/DawgCTF/audio-radio/TagYoureIt.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

30 lines (24 loc) · 1.75 KB Raw Copy raw file Download raw file Outline Edit and raw actions

## Concept

30 lines (24 loc) · 1.75 KB Raw Copy raw file Download raw file Outline Edit and raw actions

## Objective

Reproduce the documented solution for TagYoureIt.md and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, exiftool

## Phases

### exploitation: Solution

Hmm okay.. The problem mentioned labels, I can probably see that in the file metadata. I can just use exiftool. I see a flag in Lyrics but it's prefixed with DogeCTF so I'm ignoring it. Ah, look at Comment. It's tough to read, but I can manually retype this and validate it. Thankfully, it worked! Flag: <REDACTED_FLAG>

**Expected:** ❯ exiftool retaliate.mp3
ExifTool Version Number         : 12.21
File Name                       : retaliate.mp3
Directory                       : .
File Size                       : 2.8 MiB
...
...
...
Lyrics                          : [Verse 1].I don't know what's going on.I'm feeling weak, but I feel so strong.And I won't fight, and I won't run.Don't need a knife, I need a gun.[Bridge].Don't need a knife, I need a gun.[Chorus].Retaliate, retaliate.Retaliate, retaliate.Retaliate, retaliate.[Syllabic improvisation].[Outro].Retaliate.Retaliate.Retaliate.[Syllabic improvisation].[<REDACTED_FLAG>]
Comment                         : Ḑ̶͙̀á̴̡̳͈̏ẃ̸͇͚g̸̭̣̱͂C̵̹̆̂Ṱ̴̡͍̀F̴̻͚͐̿̄{̴̟̃̀̐w̵̺̻͒̔͋h̴̭͛0̵͍̤͒͆͝_̷̟̈́͘̚d̶͙͕͜͝0̶͕͚͎̏̚w̸̦͙̃̽ǹ̷͙͚l̶̛̜̈́0̴̧̱͓͝a̶̘̮͚̿̈́ď̷̡̬́ŝ̴̢͔̌͝ͅ_̶̬̺͛̎̈́ͅm̵̳͗ű̶͎̊s̷̰̀̄͆1̸͕͖̈́c̶͔͆_̷̢̧̔̉̚â̵̙̔ǹ̵̖̦͈̇̿ỵ̴̬̓̔m̸̛͉̩̑0̸̮͓̏̊̀r̴͇͕̈́̄̉3̶̙̭͎͋̚͝?̴͔̟̩͊͛}̴̤̲͂͜
Date/Time Original              : 2015
Duration                        : 0:03:04 (approx)

## Source

- Repository: `url/github-com-f990404b3b`
- Path: `https://github.com/cieran/writeups/blob/main/DawgCTF/audio-radio/TagYoureIt.md`
- Commit: ``
- URL: https://github.com/cieran/writeups/blob/main/DawgCTF/audio-radio/TagYoureIt.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# LIT CTF 2026 - Youtube Adventure Write-Up - Miscellaneous

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEDEC45F214DB9D2`
> Repository: CyberCoder-bit/LIT-CTF-2026
> Original path: misc/youtube-adventure/youtube-adventure.md
> Source: https://github.com/CyberCoder-bit/LIT-CTF-2026/blob/5e7468044d869f5a0b698540435fdb1b22dfc4a6/misc/youtube-adventure/youtube-adventure.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** LIT CTF 2026
**Difficulty:** 

## Description

Quest 1: Link: https://youtu.be/wKz32opINzo Looking at the video, we see a pipe maze, and after solving it, we see color orange is the correct answer. Looking at the description of the video, we see some text, and since orange is the correct answer, we record bUB. Quest 2: Link: https://youtu.be/p1OGNSLqnZI By switching our subtitles to English (United States) instead of English, we see the hidden text TdD. Additionally, by trying the links shown in the video, we see that the third link leads us to Quest 3. Quest 3: Link: https://www.youtube.com/watch?v=Vjf_5VHYy3w Around 6 seconds, we see the gray hidden text NyM. Also, by scrolling down in the description, we find the link to Quest 4. Ques

## Concept

Quest 1: Link: https://youtu.be/wKz32opINzo Looking at the video, we see a pipe maze, and after solving it, we see color orange is the correct answer. Looking at the description of the video, we see some text, and since orange is the correct answer, we record bUB. Quest 2: Link: https://youtu.be/p1OGNSLqnZI By switching our subtitles to English (United States) instead of English, we see the hidden text TdD. Additionally, by trying the links shown in the video, we see that the third link leads us to Quest 3. Quest 3: Link: https://www.youtube.com/watch?v=Vjf_5VHYy3w Around 6 seconds, we see the gray hidden text NyM. Also, by scrolling down in the description, we find the link to Quest 4. Ques

## Objective

Reproduce the documented solution for LIT CTF 2026 - Youtube Adventure Write-Up - Miscellaneous and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Phases

### exploitation: Solution:

Quest 1: Link: https://youtu.be/wKz32opINzo Looking at the video, we see a pipe maze, and after solving it, we see color orange is the correct answer. Looking at the description of the video, we see some text, and since orange is the correct answer, we record bUB. Quest 2: Link: https://youtu.be/p1OGNSLqnZI By switching our subtitles to English (United States) instead of English, we see the hidden text TdD. Additionally, by trying the links shown in the video, we see that the third link leads us

Documented artifact:
Lorem ipsum dolor sit amet...
Red: qxU
Orange: bUB
Yellow: sGd
Green: bPA
Blue: mrT
Purple: MTa
Pink: Q==

**Expected:** we see a pipe maze, and after solving it, we see color orange is the correct answer.

### exploitation: Solution: (command 2)

Quest 1: Link: https://youtu.be/wKz32opINzo Looking at the video, we see a pipe maze, and after solving it, we see color orange is the correct answer. Looking at the description of the video, we see some text, and since orange is the correct answer, we record bUB. Quest 2: Link: https://youtu.be/p1OGNSLqnZI By switching our subtitles to English (United States) instead of English, we see the hidden text TdD. Additionally, by trying the links shown in the video, we see that the third link leads us

Documented artifact:
↑
↓
↑
↑
↑
↑
↑
↓
↓

**Expected:** we see a pipe maze, and after solving it, we see color orange is the correct answer.

### exploitation: Solution: (command 3)

Quest 1: Link: https://youtu.be/wKz32opINzo Looking at the video, we see a pipe maze, and after solving it, we see color orange is the correct answer. Looking at the description of the video, we see some text, and since orange is the correct answer, we record bUB. Quest 2: Link: https://youtu.be/p1OGNSLqnZI By switching our subtitles to English (United States) instead of English, we see the hidden text TdD. Additionally, by trying the links shown in the video, we see that the third link leads us

```bash
echo "bUBTdDNyMTAx" | base64 -d
m@St3r101
```

**Expected:** we see a pipe maze, and after solving it, we see color orange is the correct answer.

## Source

- Repository: `CyberCoder-bit/LIT-CTF-2026`
- Path: `misc/youtube-adventure/youtube-adventure.md`
- Commit: `5e7468044d869f5a0b698540435fdb1b22dfc4a6`
- URL: https://github.com/CyberCoder-bit/LIT-CTF-2026/blob/5e7468044d869f5a0b698540435fdb1b22dfc4a6/misc/youtube-adventure/youtube-adventure.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

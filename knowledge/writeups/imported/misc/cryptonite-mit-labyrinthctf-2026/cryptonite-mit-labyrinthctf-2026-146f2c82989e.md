# 24. acropolis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-42C36AA0DA78A5C5`
> Repository: Cryptonite-MIT/LabyrinthCTF-2026
> Original path: 24_acropolis/README.md
> Source: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/24_acropolis/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** LabyrinthCTF 2026
**Difficulty:** 

## Description

You’ve intercepted an email from Ariadne to Theseus. Icarus found an old phone in Daedalus’s workshop below the Acropolis, and something on it caught her attention. They might be the closest anyone has come to finding a way out of the Labyrinth.

## Concept

You’ve intercepted an email from Ariadne to Theseus. Icarus found an old phone in Daedalus’s workshop below the Acropolis, and something on it caught her attention. They might be the closest anyone has come to finding a way out of the Labyrinth.

## Objective

Reproduce the documented solution for 24. acropolis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve

## Tools

file, dcode

## Phases

### exploitation: Solve

The challenge provides you with an eml file with two attachments - hexagon.txt and a cropped screenshot from an old Gemini Pro 7 as mentioned in the email. The screenshot gives us a protected pastebin link, however the password seems to be cropped: Acropalypse is a privacy vulnerability disclosed in early 2023 in which the cropped image looked fine but part of the original images data was still hidden inside the file. The cropped part of the screenshot can be recovered using https://acropalypse.

Documented artifact:
Wall: 2
Shelf: 3
Volume: 11
Page: 192

hexagon.txt: 2gzgxhjwimbuj1ppp4ccwaku4rhi1m9djy8600n1hmfwecl0ua5yo696o148yc5gx334ldmgbmlwvr2tw7krezkjtxerbhru5puf7thje221i70u1db670c61qrr4jgl64wlk1nvfkianh1q7ueledzs3tkhjbjrsqxrmbrq718qsh30li7d28amje347maeuqgtoy35vknmrx7vz8n6k0gcrv7b21mtb3tir4rf4olkp68gw3mc6ctiyvpau3341kw1vopmjp6eu62luaurwzuvgw0hwop27uwd6rg16w32qwv43cqmjbrjfxbttac6vbx17ca2csry5ncjnozv8rk9jk4mwwpsp66uxiumaezn825ntc34ez42cblpcognxy49zpj8jomd6o9i6pqvipt520yg5v1k6n325v0ud6cvcdtw68bp5rdlfhufjhkp1b453utw3uwvwwnaddsemzpcg4sdn51odqtzu94bqok2k5oeoogeyasnopq41gw2tc6i9imzr7zonjfpwmycsvr9331xiyai3tzcz4extaef9mdy19fuek2in0wcr63951mk6bikt3goxjaby6v4fqzbkssw87xjneuhj9r7rz6eaufoz0dw9ku6irbxcy3gt3nhqzu1r82uxbzpus8z6wuri8obrvly597rp2wb73gic42esio50a9h7yjg8r80fipsou1xqdgi8w5pzilp2vzbn0nitg50tcfulmrz5l3r0muayctamj59gbq7r9mxsk0qc4za8q9kstrrp5zus35soa9efss29dsfjiksatw11p7c1hzunjpo1go130qaq4cy8y6idvun75kzsbh1mk2yco1omsvjhong2u6ftbnic4zvj6m9iqyy3ofyn28rq51qb86h4mdv7trp3b7t5vhjtjmgn

**Expected:** I‌​‌'‌​​v​‌​e​​​ ​​​s​​​t​​​o​​‌r​​​e‌‌‌d‌​‌ ​​‌t​​​h‌​​e​​​ ​​​a​​‌r​​‌c​‌​h​​​i​‌‌v​‌‌e​‌‌ ​‌​i‌‌‌n‌​​ ‌​​a​​​ ​‌​l‌​‌i​​‌b‌​‌r​​​a‌​​r​‌‌y‌​​ ‌‌​t‌​​h​‌​a​​​t‌‌​ ​​​h‌​​o‌​‌l‌‌‌d​​‌s​‌​ ​‌‌e​‌‌v​​‌e​​‌r‌‌​y‌​‌ ‌‌‌p​​​a​​‌g‌‌​e‌‌​ ‌​‌t‌‌​h​‌​a‌​​t‌​‌ ​​‌c​‌‌o‌​‌u‌‌​l‌‌‌d‌​​ ‌​​e‌​​v​​‌e​​​r​​​ ‌‌‌b​‌​e​‌​ ​‌​w‌‌​r‌​‌i​​​t​‌‌t‌‌​e‌​‌n​‌‌.​​‌ ‌​​H‌​‌i​​‌d‌​‌i​​​n‌‌​g​​​ ​‌​i​‌​n‌​​ ‌​​p​​​l​‌‌a​‌‌i​​‌n​​‌ ​‌‌s​‌​i‌​‌g​‌‌h‌​‌t​‌‌ ​‌​o​‌​f‌​‌f​​​e‌​​r​​‌s‌‌‌ ​‌‌p​​‌r​​​e​​‌t​​​t​‌​y‌‌​ ​‌‌g​‌‌o‌‌‌o‌‌‌d‌​‌ ‌‌‌protection, since nobody knows where to look.

## Source

- Repository: `Cryptonite-MIT/LabyrinthCTF-2026`
- Path: `24_acropolis/README.md`
- Commit: `0eb9e29e23806224cfb92a1fe439726b29a17ce6`
- URL: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/24_acropolis/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

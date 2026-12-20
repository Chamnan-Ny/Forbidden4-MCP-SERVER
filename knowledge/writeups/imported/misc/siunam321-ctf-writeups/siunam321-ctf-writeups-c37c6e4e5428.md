# de-compressed

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6287B98AA7003624`
> Repository: siunam321/CTF-Writeups
> Original path: DamCTF-2023/misc/de-compressed/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DamCTF-2023/misc/de-compressed/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** DamCTF 2023
**Difficulty:** 

## Description

111 solves / 368 points Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Concept

111 solves / 368 points Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Objective

Reproduce the documented solution for de-compressed and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

strings, file, dig

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: After decompressed, it inflated a README.txt file: Hmm... Seems nothing? In the challenge's description, it said: "use your skills in steganography to uncover whatever else might be hiding". Let's use strings to list out all the strings inside the ZIP file: Hmm?? secret.txt? hexdump: Hmm... Looks like there are 2 PK file signature (50 4b 03 04). Also this blog about ZIP steganography helped me a lot: Therefore, there are 2 ZIP file in message.zip: We ca

```bash
┌[siunam♥earth]-(~/ctf/DamCTF-2023/misc/de-compressed)-[2023.04.08|19:39:02(HKT)]
└> file message.zip
message.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
┌[siunam♥earth]-(~/ctf/DamCTF-2023/misc/de-compressed)-[2023.04.08|19:39:04(HKT)]
└> unzip message.zip
Archive:  message.zip
  inflating: README.txt
```

**Expected:** ┌[siunam♥earth]-(~/ctf/DamCTF-2023/misc/de-compressed)-[2023.04.08|19:40:35(HKT)]
└> hexdump -C message.zip
00000000  50 4b 03 04 14 00 00 00  08 00 12 5b 6a 56 6e 36  |PK.........[jVn6|
00000010  62 bf 37 01 00 00 15 02  00 00 0a 00 00 00 52 45  |b.7...........RE|
00000020  41 44 4d 45 2e 74 78 74  3d 91 4d 8e c3 30 08 85  |ADME.txt=.M..0..|
[...]
00000150  7b d0 93 fb 50 7c 39 63  f9 3f 2e e7 75 b3 7f 50  |{...P|9c.?..u..P|
00000160  4b 03 04 14 00 00 00 08  00 12 5b 6a 56 1a 3d 07  |K.........[jV.=.|
00000170  10 97 01 00 00 38 08 00  00 0a 00 00 00 73 65 63  |.....8.......sec|
00000180  72 65 74 2e 74 78 74 95  55 4b 72 83 30 0c dd 73  |ret.txt.UKr.0..s|
[...]

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: After decompressed, it inflated a README.txt file: Hmm... Seems nothing? In the challenge's description, it said: "use your skills in steganography to uncover whatever else might be hiding". Let's use strings to list out all the strings inside the ZIP file: Hmm?? secret.txt? hexdump: Hmm... Looks like there are 2 PK file signature (50 4b 03 04). Also this blog about ZIP steganography helped me a lot: Therefore, there are 2 ZIP file in message.zip: We ca

```bash
┌[siunam♥earth]-(~/ctf/DamCTF-2023/misc/de-compressed)-[2023.04.08|19:39:06(HKT)]
└> cat README.txt
Dear Sylvia,

I wanted to let you know that I have decided to resign from the team, effective immediately. I have been offered a better opportunity elsewhere and I believe it is in my best interest to pursue it.

Please do not be concerned about the success of the mission. I have confidence in the remaining members of the team, and I am sure they will be able to complete it without any problems.

I apologize for any inconvenience my departure may cause, and I hope you will understand my decision.

Sincerely,

Twilight
```

**Expected:** ┌[siunam♥earth]-(~/ctf/DamCTF-2023/misc/de-compressed)-[2023.04.08|19:40:35(HKT)]
└> hexdump -C message.zip
00000000  50 4b 03 04 14 00 00 00  08 00 12 5b 6a 56 6e 36  |PK.........[jVn6|
00000010  62 bf 37 01 00 00 15 02  00 00 0a 00 00 00 52 45  |b.7...........RE|
00000020  41 44 4d 45 2e 74 78 74  3d 91 4d 8e c3 30 08 85  |ADME.txt=.M..0..|
[...]
00000150  7b d0 93 fb 50 7c 39 63  f9 3f 2e e7 75 b3 7f 50  |{...P|9c.?..u..P|
00000160  4b 03 04 14 00 00 00 08  00 12 5b 6a 56 1a 3d 07  |K.........[jV.=.|
00000170  10 97 01 00 00 38 08 00  00 0a 00 00 00 73 65 63  |.....8.......sec|
00000180  72 65 74 2e 74 78 74 95  55 4b 72 83 30 0c dd 73  |ret.txt.UKr.0..s|
[...]

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file: After decompressed, it inflated a README.txt file: Hmm... Seems nothing? In the challenge's description, it said: "use your skills in steganography to uncover whatever else might be hiding". Let's use strings to list out all the strings inside the ZIP file: Hmm?? secret.txt? hexdump: Hmm... Looks like there are 2 PK file signature (50 4b 03 04). Also this blog about ZIP steganography helped me a lot: Therefore, there are 2 ZIP file in message.zip: We ca

```bash
┌[siunam♥earth]-(~/ctf/DamCTF-2023/misc/de-compressed)-[2023.04.08|19:39:08(HKT)]
└> strings message.zip
[jVn6b
README.txt=
46X6i
(MT>
P|9c
secret.txt
<q9K
 ^o4
U#q@
}Zpdlt
[jVn6b
README.txtPK
```

**Expected:** ┌[siunam♥earth]-(~/ctf/DamCTF-2023/misc/de-compressed)-[2023.04.08|19:40:35(HKT)]
└> hexdump -C message.zip
00000000  50 4b 03 04 14 00 00 00  08 00 12 5b 6a 56 6e 36  |PK.........[jVn6|
00000010  62 bf 37 01 00 00 15 02  00 00 0a 00 00 00 52 45  |b.7...........RE|
00000020  41 44 4d 45 2e 74 78 74  3d 91 4d 8e c3 30 08 85  |ADME.txt=.M..0..|
[...]
00000150  7b d0 93 fb 50 7c 39 63  f9 3f 2e e7 75 b3 7f 50  |{...P|9c.?..u..P|
00000160  4b 03 04 14 00 00 00 08  00 12 5b 6a 56 1a 3d 07  |K.........[jV.=.|
00000170  10 97 01 00 00 38 08 00  00 0a 00 00 00 73 65 63  |.....8.......sec|
00000180  72 65 74 2e 74 78 74 95  55 4b 72 83 30 0c dd 73  |ret.txt.UKr.0..s|
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `DamCTF-2023/misc/de-compressed/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DamCTF-2023/misc/de-compressed/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

---
id: challenge-de-compressed-6436ce
name: de-compressed
description: 111 solves / 368 points Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆
category: misc
triggers: [de-compressed, encoding, damctf 2023]
tools: [strings, file, dig]
artifacts: [.txt, .zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-c37c6e4e5428
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# de-compressed

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-c37c6e4e5428.json` (`TECH-6287B98AA7003624`)
**Source validation:** `imported`

## When to use

- de-compressed
- encoding
- DamCTF 2023

## Steps

### 1. Find the flag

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

**Expected:** ┌[siunam♥earth]-(~/ctf/DamCTF-2023/misc/de-compressed)-[2023.04.08|19:40:35(HKT)] └> hexdump -C message.zip 00000000 50 4b 03 04 14 00 00 00 08 00 12 5b 6a 56 6e 36 |PK.........[jVn6| 00000010 62 bf 37 01 00 00 15 02 00 00 0a 00 00 00 52 45 |b.7...........RE| 00000020 41 44 4d 45 2e 74 78 74 3d 91 4d 8e c3 30 08 85 |ADME.txt=.M..0..| [...] 00000150 7b d0 93 fb 50 7c 39 63 f9 3f 2e e7 75 b3 7f 50 |{...P|9c.?..u..P| 00000160 4b 03 04 14 00 00 00 08 00 12 5b 6a 56 1a 3d 07 |K.........[jV.=.| 000001

### 2. Find the flag (command 2)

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

**Expected:** ┌[siunam♥earth]-(~/ctf/DamCTF-2023/misc/de-compressed)-[2023.04.08|19:40:35(HKT)] └> hexdump -C message.zip 00000000 50 4b 03 04 14 00 00 00 08 00 12 5b 6a 56 6e 36 |PK.........[jVn6| 00000010 62 bf 37 01 00 00 15 02 00 00 0a 00 00 00 52 45 |b.7...........RE| 00000020 41 44 4d 45 2e 74 78 74 3d 91 4d 8e c3 30 08 85 |ADME.txt=.M..0..| [...] 00000150 7b d0 93 fb 50 7c 39 63 f9 3f 2e e7 75 b3 7f 50 |{...P|9c.?..u..P| 00000160 4b 03 04 14 00 00 00 08 00 12 5b 6a 56 1a 3d 07 |K.........[jV.=.| 000001

### 3. Find the flag (command 3)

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

**Expected:** ┌[siunam♥earth]-(~/ctf/DamCTF-2023/misc/de-compressed)-[2023.04.08|19:40:35(HKT)] └> hexdump -C message.zip 00000000 50 4b 03 04 14 00 00 00 08 00 12 5b 6a 56 6e 36 |PK.........[jVn6| 00000010 62 bf 37 01 00 00 15 02 00 00 0a 00 00 00 52 45 |b.7...........RE| 00000020 41 44 4d 45 2e 74 78 74 3d 91 4d 8e c3 30 08 85 |ADME.txt=.M..0..| [...] 00000150 7b d0 93 fb 50 7c 39 63 f9 3f 2e e7 75 b3 7f 50 |{...P|9c.?..u..P| 00000160 4b 03 04 14 00 00 00 08 00 12 5b 6a 56 1a 3d 07 |K.........[jV.=.| 000001

## Placeholders to review

`HKT`, `README`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

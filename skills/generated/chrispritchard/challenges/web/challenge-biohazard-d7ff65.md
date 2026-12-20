---
id: challenge-biohazard-d7ff65
name: Biohazard
description: Pretty much guessed all these with cyberchef. Impressive that it worked first time. base64 > base32: RlRQIHVzZXI6IG base32 > base58?: h1bnRlciwgRlRQIHBh base64 > binary > charcode: c3M6IHlvdV9jYW50X2h base58 > charcode: pZGVfZm9yZXZlcg==
category: web
triggers: [biohazard, general, tryhackme]
tools: [file, binwalk, exiftool, steghide, cyberchef]
artifacts: [.txt, .jpg, .gz]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: chrispritchard-ctf-writeups-67ef04e3a25e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Biohazard

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-67ef04e3a25e.json` (`TECH-50E01303647CDD7A`)
**Source validation:** `imported`

## When to use

- Biohazard
- general
- TryHackMe

## Steps

### 1. Crests

Pretty much guessed all these with cyberchef. Impressive that it worked first time. base64 > base32: RlRQIHVzZXI6IG base32 > base58?: h1bnRlciwgRlRQIHBh base64 > binary > charcode: c3M6IHlvdV9jYW50X2h base58 > charcode: pZGVfZm9yZXZlcg== Documented artifact: crest 1: S0pXRkVVS0pKQkxIVVdTWUpFM0VTUlk9 Hint 1: Crest 1 has been encoded twice Hint 2: Crest 1 contanis 14 letters Note: You need to collect all 4 crests, combine and decode to reavel another path The combination should be crest 1 + crest 2 + crest 3 + crest 4. Also, the combination is a type of encoded base and you need to decode it

### 2. Crests (command 2)

Pretty much guessed all these with cyberchef. Impressive that it worked first time. base64 > base32: RlRQIHVzZXI6IG base32 > base58?: h1bnRlciwgRlRQIHBh base64 > binary > charcode: c3M6IHlvdV9jYW50X2h base58 > charcode: pZGVfZm9yZXZlcg== Documented artifact: crest 2: GVFWK5KHK5WTGTCILE4DKY3DNN4GQQRTM5AVCTKE Hint 1: Crest 2 has been encoded twice Hint 2: Crest 2 contanis 18 letters Note: You need to collect all 4 crests, combine and decode to reavel another path The combination should be crest 1 + crest 2 + crest 3 + crest 4. Also, the combination is a type of encoded base and you need to decode it

### 3. Crests (command 3)

Pretty much guessed all these with cyberchef. Impressive that it worked first time. base64 > base32: RlRQIHVzZXI6IG base32 > base58?: h1bnRlciwgRlRQIHBh base64 > binary > charcode: c3M6IHlvdV9jYW50X2h base58 > charcode: pZGVfZm9yZXZlcg== Documented artifact: crest 3: MDAxMTAxMTAgMDAxMTAwMTEgMDAxMDAwMDAgMDAxMTAwMTEgMDAxMTAwMTEgMDAxMDAwMDAgMDAxMTAxMDAgMDExMDAxMDAgMDAxMDAwMDAgMDAxMTAwMTEgMDAxMTAxMTAgMDAxMDAwMDAgMDAxMTAxMDAgMDAxMTEwMDEgMDAxMDAwMDAgMDAxMTAxMDAgMDAxMTEwMDAgMDAxMDAwMDAgMDAxMTAxMTAgMDExMDAwMTEgMDAxMDAwMDAgMDAxMTAxMTEgMDAxMTAxMTAgMDAxMDAwMDAgMDAxMTAxMTAgMDAxMTAxMDAgMDAxMDAwMDAgMDAxMTAxMDEgMDAxMTAxMTAgMDAxMDAwMDAgMDAxMTAwMTEgMDAxMTEwMDEgMDAxMDAwMDAgMDAxMTAxMTAgMDExMDAwMDEgMDAxMDAwMDAgMDAxMTAxMDEgMDAxMTEwMDEgMDAxMDAwMDAgMDAxMTAxMDEgMDAxMTAxMTEgMDAxMDAwMDAgMDAxMTAwMTEgMDAxMTAxMDEgMDAxMDAwMDAgMDAxMTAwMTEgMDAxMTAwMDAgMDAxMDAwMDAgMDAxMTAxMDEgMDAxMTEwMDAgMDAxMDAwMDAgMDAxMTAwMTEgMDAxMTAwMTAgMDAxMDAwMDAgMDAxMTAxMTAgMDAxMTEwMDA= Hint 1: Crest 3 has been encoded three times Hint 2: Crest 

### 4. FTP

Three images, a gpg encrypted file and a important.txt file (grabbed them all with mget *). The important file said: I guessed steghide, but the hint was hide, comment and walk away: obviously steghide, exiftool and binwalk steghide with no passphrase on 001-key.jpg revealed key-001.txt, which contained cGxhbnQ0Ml9jYW. That base 64 decodes to plant32_ca exiftool on 002-key.jpg revealed 5fYmVfZGVzdHJveV9 binwalk -e on 003-key.jpg revealed key-003.txt: 3aXRoX3Zqb2x0 all three base 64 decoded was: Documented artifact: Jill, I think the helmet key is inside the text file, but I have no clue on decrypting stuff. Also, I come across a /hidden_closet/ door but it was locked. From, Barry

**Expected:** revealed key-001.

### 5. Website again

extracting the book revealed the ssh username: umbrella_guest

```bash
/hidden_closet/             VISITED - revealed SSH password behind a wolf medal T_virus_rules
                                    - also the following cipher: wpbwbxr wpkzg pltwnhro, txrks_xfqsxrd_bvv_fy_rvmexa_ajk
/studyRoom/                 VISITED - revealed a 'sealed book' containing doom.tar.gz
```

### 6. ssh

ls -lA revealed .jailcell in the home folder, containing chris.txt. This contained the name of the traitor and the vignere key for MO disk 1: albert The decoded cipher from the hidden_closet was: weasker login password, stars_members_are_my_guinea_pig weasker had full access as a sudoer. sudo -i got me access to /root/root.txt: Documented artifact: In the state of emergency, Jill, Barry and Chris are reaching the helipad and awaiting for the helicopter support. Suddenly, the Tyrant jump out from nowhere. After a tough fight, brad, throw a rocket launcher on the helipad. Without thinking twice, Jill pick up the launcher and fire at the Tyrant. The Tyrant shredded into pieces and the Mansion was blowed. The survivor able to escape with the helicopter and prepare for their next fight. The End flag: <REDACTED_HASH>

**Expected:** revealed .

## Placeholders to review

`VISITED`, `SSH`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

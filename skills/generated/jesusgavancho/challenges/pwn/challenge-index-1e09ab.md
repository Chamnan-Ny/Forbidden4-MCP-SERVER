---
id: challenge-index-1e09ab
name: index (311610)
description: CyberChef is a swiss army knife for cryptography. Especially, "Magic" tool can process the given hashes automatically. So it's recommended to use the "Magic" at first. It can be found on the left pane.
category: pwn
triggers: [index, general, unknown]
tools: [python, strings, file, hashcat, openssl, cyberchef]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-5adb53b86be5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# index

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-5adb53b86be5.json` (`TECH-CCC9E3FEC1181A90`)
**Source validation:** `imported`

## When to use

- index
- general
- Unknown

## Steps

### 1. OSINT

Before cracking, hashes might be revealed online so worth searching them with search engines. Below are Google Dorks for this purpose. Note that hashes are surrounded with double-quotes. Also we can use online tools to decrypt.

```bash
"WVLY0mgH0RtUI"
"5d41402abc4b2a76b9719d911017c592"
```

**Expected:** revealed online so worth searching them with search engines.

### 2. Manual Identification

The following cryptos mean "hello".

**Expected:** # Base32 NBSWY3DPEB3W64TMMQ====== # Base58 StV1DL6CwTryKyV # Base64 aGVsbG8gd29ybGQ= # Binary 01101000 01100101 01101100 01101100 01101111 00100000 01110111 01101111 01110010 01101100 01100100 # Decimal 104 101 108 108 111 32 119 111 114 108 100 # Hex 68 65 6c 6c 6f 20 77 6f 72 6c 64 68656c6c6f20776f726c64 # Morse Code .... . .-.. .-.. --- .-- --- .-. .-.. -.. # MD4 aa010fbc1d14c795d86ef98c95479d17 # MD5 5eb63bbbe01eeed093cb22bb8f5acdc3 # ROT13 uryyb jbeyq # ROT47 96==@ H@C=5 # SHA1 2aae6c35c94f

### 3. Fetch Wordlists

Wordlistctl is a CLI that fetches, installs and searches wordlist archives from websites and torrent peers. To fetch the wordlist, run as follow:

```bash
# -l: Wordlist
# -d: Decompress and remove archive
wordlistctl fetch -l dogs -d /usr/share/wordlists/misc/dogs.txt
wordlistctl fetch -l top_1000_usa_malenames_english -d /usr/share/wordlists/misc/top_1000_usa_malename_english.txt
wordlistctl fetch -l femalenames-usa-top1000 -d /usr/share/wordlists/usernames/femalenames-usa-top1000
```

### 4. Custom Wordlist

Below are some techniques to customize wordlists.

```bash
# Replace all 'c' with '$'
sed 's/c/$/g' origin.txt > new.txt

# Toggle the case of the second character
sed 's/\(.\)\(.\)\(.*\)/\1\U\2\E\3/g' origin.txt > new.txt
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

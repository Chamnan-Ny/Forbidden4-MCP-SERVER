---
id: challenge-sha1-sha256-sha512-ed365e
name: sha1 sha256 sha512
description: Public write-up for sha1 sha256 sha512.
category: pwn
triggers: [sha1 sha256 sha512, general, unknown, sha1, sha256, sha512]
tools: [hashcat, john, openssl]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-adf20f22f610
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# sha1 sha256 sha512

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-adf20f22f610.json` (`TECH-9CDC08D8E2C6A260`)
**Source validation:** `imported`

## When to use

- sha1 sha256 sha512
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
john --format=raw-sha1 --wordlist=wordlist.txt hash.txt

hashcat -m 100 -a 0 hash.txt wordlist.txt

# using mask e.g. 5 characters
# ?a: all type of character
hashcat -m 100  -a 3 ?a?a?a?a?a
# ?d: decimal
hashcat -m 100 -a 3 ?d?d?d?d?d
# ?l: alphabet (lowercase)
hashcat -m 100 -a 3 ?l?l?l?l?l
# ?u: alphabet (uppercase)
hashcat -m 100 -a 3 ?u?u?u?u?u
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
john --format=raw-sha256 --wordlist=wordlist.txt hash.txt

hashcat -m 1400 -a 0 hash.txt wordlist.txt

# using mask e.g. 5 characters
hashcat -m 1400 -a 3 ?a?a?a?a?a
```

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
john --format=raw-sha512 --wordlist=wordlist.txt hash.txt

hashcat -m 1700 -a 0 hash.txt wordlist.txt
hashcat -m 1800 -a 0 hash.txt wordlist.txt

# using mask e.g. 5 characters
hashcat -m 1700 -a 3 ?a?a?a?a?a
hashcat -m 1800 -a 3 ?a?a?a?a?a
```

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```bash
PASS='39a57...71bed'
SALT='72b5b...02a05'
echo -n $PASS > hash_and_salt.txt
echo -n '$' >> hash_and_salt.txt
echo -n $SALT >> hash_and_salt.txt
john --format=dynamic='sha512($p.$s)' --wordlist=wordlist.txt hash_and_salt.txt
```

### 5. Documented command 5

Run the documented command 5 and inspect its output.

```bash
echo -n 'hello' | sha1sum
# or
echo -n 'hello' > password.txt
sha1sum password.txt
```

### 6. Documented command 6

Run the documented command 6 and inspect its output.

```bash
echo -n 'hello' | sha256sum
# or
echo -n 'hello' > password.txt
sha256sum password.txt
```

## Placeholders to review

`PASS`, `SALT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

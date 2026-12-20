---
id: challenge-crack-zip-password-556556
name: crack zip password
description: Format the archived file to make the John to recognize it, then crack the hash using John.
category: pwn
triggers: [crack zip password, general, unknown, crack, zip, password]
tools: [wget, file, john]
artifacts: [.zip, .key, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-b95b31032208
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# crack zip password

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-b95b31032208.json` (`TECH-267925CD8E941121`)
**Source validation:** `imported`

## When to use

- crack zip password
- general
- Unknown

## Steps

### 1. John The Ripper

Format the archived file to make the John to recognize it, then crack the hash using John.

```bash
zip2john example.zip > hash.txt
john --wordlist=wordlist.txt hash.txt
```

### 2. Recover Internal Keys

First we check what files in the target zip file. Assume the encrypted.zip contains the secret.key file and we know that it contains the "secret is" string. Then we need to create a plain file with the same string "secret is". Now crack the keys using these files. For example, we get the result 8257499e 175bb63c fcbd5ff2. We can recover the password by running the following command. After that, result.txt is generated so we can see the content of the file.

```bash
# List entries
./bkcrack -L encrypted.zip
```

### 3. Recover Internal Keys (command 2)

First we check what files in the target zip file. Assume the encrypted.zip contains the secret.key file and we know that it contains the "secret is" string. Then we need to create a plain file with the same string "secret is". Now crack the keys using these files. For example, we get the result 8257499e 175bb63c fcbd5ff2. We can recover the password by running the following command. After that, result.txt is generated so we can see the content of the file.

```bash
echo -n "secret is" > plainfile
```

### 4. Recover Internal Keys (command 3)

First we check what files in the target zip file. Assume the encrypted.zip contains the secret.key file and we know that it contains the "secret is" string. Then we need to create a plain file with the same string "secret is". Now crack the keys using these files. For example, we get the result 8257499e 175bb63c fcbd5ff2. We can recover the password by running the following command. After that, result.txt is generated so we can see the content of the file.

```bash
./bkcrack -C encrypted.zip -c secret.key -p plainfile
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

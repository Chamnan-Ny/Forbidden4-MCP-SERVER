---
id: challenge-gpg-7cfa84
name: gpg
description: gpg2john First of all, you need to format the private key to make the John to recognize it. gpg2john private.key > key.txt gpg2john private_key.asc > key.txt gpg2john private_key.sig > key.txt Crack the passphrase using the formatted text. john --wordlist=wordlist.txt key.txt custom script If you cannot crack the passphrase using gpg2john for some reasons (error, etc), you can use the script as alternative. ./crackgpg.sh example.gpg passwords.txt
category: pwn
triggers: [gpg, mitigations, unknown]
tools: [file, john]
artifacts: [.key, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-5f4f335918c2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# gpg

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-5f4f335918c2.json` (`TECH-5F5F6DCCAF85602F`)
**Source validation:** `imported`

## When to use

- gpg
- mitigations
- Unknown

## Steps

### 1. 2. Import the Private Key

To list the imported keys,

```bash
gpg --import private.key
gpg --import private_key.asc
gpg --import private_key.sig
```

### 2. 2. Import the Private Key (command 2)

To list the imported keys,

```bash
gpg --list-keys
gpg --list-secret-keys
```

### 3. 3. Decrypt GPG (PGP) using the Passphrase

At that time, you'll be asked for the passphrase, so enter the passphrase you gotten in the previous section.

```bash
# -d: decrypt
gpg -d example.gpg
gpg -d example.pgp
```

### 4. Decrypt ASC File

We can decrypt .asc file by importing private key.

```bash
gpg --import private.key
gpg --decrypt example.asc
```

### 5. 1. Import a Public Key

If we have already a public key, we can import it by the following command. To list public keys, run the following command.

```bash
gpg --import public_key.asc
```

### 6. 1. Import a Public Key (command 2)

If we have already a public key, we can import it by the following command. To list public keys, run the following command.

```bash
# -k / --list-keys / --list-signatures
gpg -k
```

### 7. 2. Encrypt a Message

If the public key was added, we can encrypt a message using it. After that, hello.txt.gpg will be generated.

```bash
# -e: Encrypt
# -r: Recipient name
gpg -e -r "recipient name" example.txt

# -c: Encrypt only with symmetric cipher
gpg -c example.txt

# --cipher-algo: Encryption type
gpg --cipher-algo AES-256 -c example.txt
```

### 8. Sign

To sign a message with GPG, of course we need to GPG keys. We can generate a public/secret key by running the command below. To display the contents of the public key, run the following command. After that, we can sign a message using the public key. At this time, we’re asked for a passphrase, so we need to enter it.

```bash
gpg --gen-key

# Output
Real name: test
Email address: test@test.com
```

### 9. Sign (command 2)

To sign a message with GPG, of course we need to GPG keys. We can generate a public/secret key by running the command below. To display the contents of the public key, run the following command. After that, we can sign a message using the public key. At this time, we’re asked for a passphrase, so we need to enter it.

```bash
# -a: Ascii armored output
# --export: Export keys
# : Optional. If you want to specify the key, specify the name.
gpg -a --export 

# Output the public key file
gpg -a -o public.key --export
```

### 10. Sign (command 3)

To sign a message with GPG, of course we need to GPG keys. We can generate a public/secret key by running the command below. To display the contents of the public key, run the following command. After that, we can sign a message using the public key. At this time, we’re asked for a passphrase, so we need to enter it.

```bash
echo 'hello' | gpg --clear-sign
```

### 11. Delete Keys

First off, we can list existing keys as below. To delete specific key, run the following commands.

```bash
# List public keys
gpg --list-keys
# List secret keys
gpg --list-secret-keys
```

### 12. Delete Keys (command 2)

First off, we can list existing keys as below. To delete specific key, run the following commands.

```bash
# Delete a public key
gpg --delete-key 
# e.g.
gpg --delete-key D6BA9423021A0839CCC6F3C8C61D429110B625D4

# Delete a secret key
gpg --delete-secret-key 
# e.g.
gpg --delete-secret-key D6BA9423021A0839CCC6F3C8C61D429110B625D4
```

## Placeholders to review

`D6BA9423021A0839CCC6F3C8C61D429110B625D4`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

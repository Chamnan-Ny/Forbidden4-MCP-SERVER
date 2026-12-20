---
id: misc-hash-and-file-cracking
name: Hash and encrypted-file cracking
description: Crack raw hashes and password-protected zip/rar/7z/PDF/office/KeePass files with John the Ripper, then extract the contents.
category: misc
triggers: [hash, md5, sha1, bcrypt, ntlm, password, zip, rar, 7z, pdf, office, keepass, john, hashcat, encrypted archive]
tools: []
requires: [attachment]
auto: true
trusted: true
priority: 92
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-ninja-skills-e44c49]
references: [skill:misc-category-overview, skill:challenge-ninja-skills-e44c49]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [hash_crack, crack_file, hash_extend, payload_library]
---
# Hash and encrypted-file cracking

Try the built-in wordlists before building a custom rule set.

## 1. Raw hashes

```text
hash_crack(hashes="<hash>", hash_type="auto")
hash_crack(hashes="<hash1>\n<hash2>", wordlist="/path/list.txt", rules=true)
```

Auto-detects MD5/SHA-1/SHA-256/SHA-512, bcrypt, md5crypt, sha256crypt,
sha512crypt, NetNTLMv2, and common `$...$` formats. Uses rockyou when present,
otherwise `/usr/share/john/password.lst`, with John's rules enabled.

For a single fast hash, `hashcat -m 0 hash wordlist` is also available; use
`hash_crack` first because it handles format detection and pot parsing.

## 2. Encrypted files

```text
crack_file(relative_path="secret.zip")
crack_file(relative_path="document.pdf", extract=false)
```

Runs the matching `*2john` extractor (zip/rar/7z/pdf/office/KeePass/SSH), cracks
the hash, and for zip/7z/rar extracts into the challenge's `extracted/` folder.
If the password is found but extraction fails, inspect the `extraction` field.

## 3. Hash-length extension

If the target verifies `hash(secret || message)` rather than an HMAC:

```text
hash_extend(hash_type="sha1", message="user=guest", digest="<hex>",
            append="&admin=1", key_lengths=[8,16,24,32])
```

Try each returned variant as the new cookie/token.

## 4. Verify

A cracked password is a credential, not a flag. Use it to open the next layer,
then extract and validate the flag shape. Never put live passwords in a report.

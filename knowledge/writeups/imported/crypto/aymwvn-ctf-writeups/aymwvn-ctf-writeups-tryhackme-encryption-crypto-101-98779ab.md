# TryHackMe — Encryption - Crypto 101

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-843CB82C3EF77CBC`
> Repository: Aymwvn/CTF-Writeups
> Original path: crypto/thm_encryption-crypto101/README.md
> Source: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/crypto/thm_encryption-crypto101/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** TryHackMe
**Difficulty:** easy

## Description

🎯 Purpose of this writeup: built as a complete personal reference on encryption fundamentals — RSA, SSH key cracking, GPG, and (as a bonus, since I took my own notes on it around the same time) how HTTPS/TLS actually works. If I forget all of this in six months, this doc should rebuild the full picture on its own.

## Concept

Reproduce the documented solution for TryHackMe — Encryption - Crypto 101 and recover the flag.

## Objective

Reproduce the documented solution for TryHackMe — Encryption - Crypto 101 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 6/6 snippets parsed; none executed.

## Indicators

- RSA Fundamentals · Asymmetric vs Symmetric Cryptography · SSH Private Key Analysis · John the Ripper (Wordlist Attacks) · Hash Format Conversion (ssh2john) · GPG / PGP Key Manageme

## Tools

burpsuite, file, john

## Phases

### analysis: Step 1 — Convert the key into a crackable hash format

Why this step is necessary: John the Ripper doesn't crack SSH keys directly — it cracks hashes. ssh2john is a format-conversion utility that extracts the encrypted portion of the private key and repackages it into a hash format John understands. This same pattern (xxx2john) exists for tons of file types — zip2john, office2john, pdf2john — always the first move when you need John to attack something that isn't already a plain hash.

```bash
ssh2john id_rsa_1593558668558.id_rsa > id_rsa.hash
```

### analysis: Step 2 — Crack it with John the Ripper

Cracked in under a second: delicious Passphrase recovered: delicious

```bash
john --wordlist=/usr/share/wordlists/rockyou.txt id_rsa.hash
```

### analysis: Step 2 — Crack it with John the Ripper (command 2)

Cracked in under a second: delicious Passphrase recovered: delicious

```bash
john --show id_rsa.hash
# id_rsa_1593558668558.id_rsa:delicious
```

### analysis: Reading John's output (what all those numbers mean)

1g = 1 guess successfully cracked 0:00:00:00 = time elapsed 50.00g/s = guesses (full password attempts) per second 196800p/s / 196800c/s = candidate passwords/combinations tried per second zamora..delicious = the range of words being tried when the match landed (last word tried before success, shown for progress reference)

**Expected:** 1g 0:00:00:00 DONE (2026-08-10 13:38) 50.00g/s 196800p/s 196800c/s 196800C/s zamora..delicious

### analysis: Step 1 — Import the key

Output confirms both a public key and a secret (private) key were imported — gpg automatically detected both halves were present in the same file and loaded them into the local keyring.

```bash
gpg --import tryhackme.key
```

**Expected:** Output confirms both a public key and a secret (private) key were imported — gpg automatically detected both halves were present in the same file and loaded them into the local keyring.

### exploitation: Step 2 — Decrypt the message

What happened under the hood: the message was encrypted using the public half of this key pair (RSA 1024-bit, per the output). Since we imported the matching private key, gpg could use it to reverse the encryption — this is asymmetric encryption working exactly as designed: anyone with the public key could encrypt a message, but only the private key holder can read it back.

```bash
gpg --output decrypted.txt --decrypt message.gpg
cat decrypted.txt
```

**Expected:** You decrypted the file!
The secret word is Pineapple.

### analysis: Useful GPG commands for future reference

Perform the documented Useful GPG commands for future reference step.

```bash
gpg --import key.asc              # import a public/private key
gpg --list-keys                   # list imported public keys
gpg --list-secret-keys            # list imported private keys
gpg --decrypt file.gpg            # decrypt and print to stdout
gpg --output out.txt --decrypt file.gpg   # decrypt to a specific file
```

### analysis: Why the handoff from asymmetric → symmetric matters

Asymmetric crypto is computationally expensive — using it for the entire session's traffic would be far too slow. Instead, it's used only to safely establish a shared symmetric key, and that faster symmetric key handles the bulk data encryption from that point on. This is the same asymmetric/symmetric relationship RSA and GPG demonstrated above, just applied to web traffic.

**Expected:** Asymmetric crypto → establish trust & exchange a shared secret
        ↓
Symmetric crypto → encrypt all the actual data (much faster)

### analysis: Certificate Authorities (CAs) — how trust actually gets established

Your browser ships with a built-in list of trusted root CAs. When a website presents a certificate, the browser checks whether it was signed by one of those trusted CAs (or a CA that chains back to one). This is a digital signature in action:

Documented artifact:
Browser
   ↓ trusts
CA
   ↓ signs
example.com's certificate
   ↓
Server identity verified

### analysis: Certificate Authorities (CAs) — how trust actually gets established (command 2)

Your browser ships with a built-in list of trusted root CAs. When a website presents a certificate, the browser checks whether it was signed by one of those trusted CAs (or a CA that chains back to one). This is a digital signature in action:

Documented artifact:
CA signs the certificate using the CA's PRIVATE key
              ↓
Browser verifies that signature using the CA's PUBLIC key
              ↓
If it checks out → certificate is trusted

## Lessons Learned

- Encoding, hashing, and encryption solve three genuinely different problems — mixing them up (a common beginner mistake) leads to wrong assumptions about what's actually recoverable.
- RSA's security is entirely about the difficulty of factoring n back into p and q — everything else (the e/d math) is built on top of that one hard problem holding.
- John the Ripper never "cracks" a hash by reversing it — it's always guess-and-compare, which means a weak/reused password is the actual vulnerability, not any flaw in the hashing algorithm itself.
- The xxx2john family of tools is the real unlock — knowing that SSH keys, ZIPs, Office docs, and PDFs all have their own 2john converter means John's usefulness extends far past "cracking a raw hash someone hands you."
- HTTPS is asymmetric and symmetric crypto working together, not one or the other — asymmetric crypto's real job is just safely agreeing on a symmetric key, not encrypting the whole session.
- Trust in HTTPS is delegated, not absolute — your browser doesn't verify a site directly, it verifies that a CA it already trusts vouched for that site. The entire system depends on CAs being genuinely careful about who they issue certificates to.

## Source

- Repository: `Aymwvn/CTF-Writeups`
- Path: `crypto/thm_encryption-crypto101/README.md`
- Commit: `ab5c7caad986ebdfcc99c1677aea89f82f12d053`
- URL: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/crypto/thm_encryption-crypto101/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# SANS Holiday Hack Challenge '25

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-87261BE3CB1FE310`
> Repository: JoeLipinski/CTF-Writeups
> Original path: markdown/SANS Holiday Hack Challenge '25/Quantgnome Leap.md
> Source: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/SANS%20Holiday%20Hack%20Challenge%20'25/Quantgnome%20Leap.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Introduction 2. Setup 3. Enumeration 4. Exploitation 5. Post-Exploitation/Flag 6. Lessons Learned 7. References

## Concept

1. Introduction 2. Setup 3. Enumeration 4. Exploitation 5. Post-Exploitation/Flag 6. Lessons Learned 7. References

## Objective

Reproduce the documented solution for SANS Holiday Hack Challenge '25 and recover the flag.

## Prerequisites

- Operating System: Kali Tools Used: #SSH, #pqc-keygen

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Explore the Home Directory
- Explore the Home Directory (command 2)
- Generate PQC Keys
- Generate PQC Keys (command 2)

## Phases

### analysis: Explore the Home Directory

/usr/local/bin contains an executable pqc-keygen. Check its options:

```bash
ls -la ~
ls /usr/local/bin
```

### analysis: Explore the Home Directory (command 2)

/usr/local/bin contains an executable pqc-keygen. Check its options:

```bash
./pqc-keygen -h
```

### analysis: Generate PQC Keys

Generates 28 algorithm keys. Run with -t to display the key table: This shows all 28 algorithms, their bit sizes, NIST security levels, and types (Classical, PQC, Hybrid).

```bash
/usr/local/bin/pqc-keygen
```

**Expected:** shows all 28 algorithms, their bit sizes, NIST security levels, and types (Classical, PQC, Hybrid).

### analysis: Generate PQC Keys (command 2)

Generates 28 algorithm keys. Run with -t to display the key table: This shows all 28 algorithms, their bit sizes, NIST security levels, and types (Classical, PQC, Hybrid).

```bash
pqc-keygen -t
```

**Expected:** shows all 28 algorithms, their bit sizes, NIST security levels, and types (Classical, PQC, Hybrid).

### analysis: Identify the SSH Username

The comment on the key reveals gnome1 as the initial username.

```bash
cat ~/.ssh/id_rsa.pub
```

**Expected:** reveals gnome1 as the initial username.

### analysis: Progressive SSH Authentication

Authenticate to each account in sequence. Each successful login reveals the next target account name and explains the cryptographic upgrade: The admin banner confirms authentication with the strongest available hybrid key: ECDSA P-521 paired with ML-DSA-87 (NIST FIPS 204 security level 5 — equivalent strength to AES-256).

```bash
ssh gnome1@pqc-server.com   # RSA key (classical)
ssh gnome2@pqc-server.com   # Next key type
ssh gnome3@pqc-server.com   # Next key type
ssh gnome4@pqc-server.com   # Hybrid: ECDSA P-256 + SPHINCS+ (NIST Level 1)
ssh admin@pqc-server.com    # Hybrid: ECDSA P-521 + ML-DSA-87 (NIST Level 5)
```

### flag_recovery: Capturing the Flag

After gaining admin access, look in /opt/ for the flag: [!success] Flag <REDACTED_FLAG>

```bash
ls /opt/oqs-ssh/flag/
cat /opt/oqs-ssh/flag/flag
```

## Lessons Learned

- RSA is vulnerable to quantum attacks: Shor's algorithm running on a sufficiently powerful quantum computer can factor RSA primes. RSA keys (and ECDSA) will eventually be broken — migration to PQC is necessary.
- NIST PQC standardization: NIST standardized three PQC algorithms in 2024: ML-DSA (CRYSTALS-Dilithium, FIPS 204), SLH-DSA (SPHINCS+, FIPS 205), and ML-KEM (CRYSTALS-Kyber, FIPS 203). ML-DSA-87 is the highest security level.
- Hybrid keys for quantum agility: Combining a classical key (ECDSA) with a PQC key in a hybrid approach provides a safe migration path — if one is broken, the other still protects the session. This is the recommended first step for organizations adopting PQC.
- Open Quantum Safe (OQS): The Linux Foundation's OQS project (liboqs) provides production-ready PQC implementations integrated into OpenSSH and other tools.

## Source

- Repository: `JoeLipinski/CTF-Writeups`
- Path: `markdown/SANS Holiday Hack Challenge '25/Quantgnome Leap.md`
- Commit: `5252d88d73c4d69499573bae113eeee6ccca2699`
- URL: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/SANS%20Holiday%20Hack%20Challenge%20'25/Quantgnome%20Leap.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

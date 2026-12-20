# CTF Forensics - Disk Recovery and Extraction Patterns - DNSSEC Key Recovery from Git Commit History (Hack.lu 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9613C5F9BCC30C37`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#dnssec-key-recovery-from-git-commit-history-hacklu-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** CTF Skills
**Difficulty:** 

## Description

DNSSEC private signing keys committed to a git repository and later deleted remain permanently in the commit history. Recover the keys to set up a local BIND instance and forge DNSSEC-signed DNS responses.

## Concept

Apply the documented DNSSEC Key Recovery from Git Commit History (Hack.lu 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented DNSSEC Key Recovery from Git Commit History (Hack.lu 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- DNSSEC private signing keys committed to a git repository and later deleted remain permanently in the commit history. Recover the keys to set up a local BIND instance and forge DNS
- DNSSEC Key Recovery from Git Commit History (Hack.lu 2017)

## Tools

file, git

## Phases

### analysis: Recognize DNSSEC Key Recovery from Git Commit History (Hack.lu 2017)

DNSSEC private signing keys committed to a git repository and later deleted remain permanently in the commit history. Recover the keys to set up a local BIND instance and forge DNSSEC-signed DNS responses.

### exploitation: DNSSEC Key Recovery from Git Commit History (Hack.lu 2017)

Apply the documented dnssec key recovery from git commit history (hack.lu 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Step 1: Find commits that deleted key files
git log --all --diff-filter=D -- '*.private' '*.key' 'Kexample.*.+*.+*.key'

# Step 2: Recover the deleted key files from the commit before deletion
git show ^: > recovered.private
git show ^: > recovered.key

# Alternative: search all commits for key material
git log --all -p -- '*.private' | grep -A 20 'Private-key-format'

# Step 3: Verify key contents
cat recovered.private
# Private-key-format: v1.3
# Algorithm: 5 (RSASHA1)
# ...

# Step 4: Use recovered keys to forge DNSSEC-signed responses
# Configure BIND with the recovered signing keys and sign the zone
dnssec-signzone -K /path/to/keys -o example.com zone.db
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#dnssec-key-recovery-from-git-commit-history-hacklu-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

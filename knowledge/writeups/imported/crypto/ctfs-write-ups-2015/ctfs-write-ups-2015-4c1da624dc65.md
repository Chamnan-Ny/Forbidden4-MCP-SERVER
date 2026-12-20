# Pragyan CTF 2015: Roman

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3AF301F11BAC6434`
> Repository: ctfs/write-ups-2015
> Original path: pragyan-ctf-2015/crypto/roman/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/crypto/roman/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Pragyan CTF 2015
**Difficulty:** 

## Description

by polym After extracting the gzipped tar archive using tar xzvf question2.tar.gz, we are given two files, clue and encrypt: One of the "greatest roman generals of all time" is caesar, so maybe we have to do decrypt this ciphertext using the Caesar Rot cipher, e.g. using rot.py, lowercase only. We see deltaforceatnit, which is the flag. NOTE: The ROT value here is therefore 23:

## Concept

by polym After extracting the gzipped tar archive using tar xzvf question2.tar.gz, we are given two files, clue and encrypt: One of the "greatest roman generals of all time" is caesar, so maybe we have to do decrypt this ciphertext using the Caesar Rot cipher, e.g. using rot.py, lowercase only. We see deltaforceatnit, which is the flag. NOTE: The ROT value here is therefore 23:

## Objective

Reproduce the documented solution for Pragyan CTF 2015: Roman and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python

## Phases

### analysis: Write-up

by polym After extracting the gzipped tar archive using tar xzvf question2.tar.gz, we are given two files, clue and encrypt: One of the "greatest roman generals of all time" is caesar, so maybe we have to do decrypt this ciphertext using the Caesar Rot cipher, e.g. using rot.py, lowercase only. We see deltaforceatnit, which is the flag. NOTE: The ROT value here is therefore 23:

```bash
cat clue
\#greatest roman generals of all time
cat encrypt
ghowdirufhdwqlw
```

**Expected:** We see deltaforceatnit, which is the flag.

### analysis: Write-up (command 2)

by polym After extracting the gzipped tar archive using tar xzvf question2.tar.gz, we are given two files, clue and encrypt: One of the "greatest roman generals of all time" is caesar, so maybe we have to do decrypt this ciphertext using the Caesar Rot cipher, e.g. using rot.py, lowercase only. We see deltaforceatnit, which is the flag. NOTE: The ROT value here is therefore 23:

```bash
for i in {0..25}; do python rot.py $i ghowdirufhdwqlw; done
ghowdirufhdwqlw
hipxejsvgiexrmx
ijqyfktwhjfysny
jkrzgluxikgztoz
klsahmvyjlhaupa
lmtbinwzkmibvqb
mnucjoxalnjcwrc
novdkpybmokdxsd
opwelqzcnpleyte
pqxfmradoqmfzuf
qrygnsbeprngavg
rszhotcfqsohbwh
staipudgrtpicxi
tubjqvehsuqjdyj
uvckrwfitvrkezk
vwdlsxgjuwslfal
wxemtyhkvxtmgbm
xyfnuzilwyunhcn
yzgovajmxzvoido
zahpwbknyawpjep
abiqxclozbxqkfq
bcjrydmpacyrlgr
cdkszenqbdzsmhs
deltaforceatnit
efmubgpsdfbuoju
fgnvchqtegcvpkv
```

**Expected:** We see deltaforceatnit, which is the flag.

### analysis: Write-up (command 3)

by polym After extracting the gzipped tar archive using tar xzvf question2.tar.gz, we are given two files, clue and encrypt: One of the "greatest roman generals of all time" is caesar, so maybe we have to do decrypt this ciphertext using the Caesar Rot cipher, e.g. using rot.py, lowercase only. We see deltaforceatnit, which is the flag. NOTE: The ROT value here is therefore 23:

```bash
python rot.py 23 ghowdirufhdwqlw
deltaforceatnit
```

**Expected:** We see deltaforceatnit, which is the flag.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `pragyan-ctf-2015/crypto/roman/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/crypto/roman/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

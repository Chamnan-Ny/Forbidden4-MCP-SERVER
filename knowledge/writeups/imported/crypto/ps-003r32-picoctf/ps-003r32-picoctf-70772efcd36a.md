# credstuff

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4122936C32DF0C34`
> Repository: PS-003R32/picoCTF
> Original path: picoCTF-2022/Cryptography/credstuff.md
> Source: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2022/Cryptography/credstuff.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

We found a leak of a blackmarket website's login credentials. Can you find the password of the user cultiris and successfully decrypt it? Download the leak here. The first user in usernames.txt corresponds to the first password in passwords.txt. The second user corresponds to the second password, and so on. In this medium level cryptography challenge, you will see after maping the password for user cultiris the password looks like a flag format <REDACTED_FLAG>. It looks like a substitution cypher. use any online tool to bruteforce it. wget the file using, Flag: <REDACTED_FLAG>

## Concept

We found a leak of a blackmarket website's login credentials. Can you find the password of the user cultiris and successfully decrypt it? Download the leak here. The first user in usernames.txt corresponds to the first password in passwords.txt. The second user corresponds to the second password, and so on. In this medium level cryptography challenge, you will see after maping the password for user cultiris the password looks like a flag format <REDACTED_FLAG>. It looks like a substitution cypher. use any online tool to bruteforce it. wget the file using, Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for credstuff and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

wget, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
wget https://artifacts.picoctf.net/c/151/leak.tar
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
tar xvf leak.tar
```

## Source

- Repository: `PS-003R32/picoCTF`
- Path: `picoCTF-2022/Cryptography/credstuff.md`
- Commit: `bcaf80b370d938d63f2b924f648d681ce5fd96da`
- URL: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2022/Cryptography/credstuff.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

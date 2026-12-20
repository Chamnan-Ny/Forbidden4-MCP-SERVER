# backdoor CTF 2015: NONAME

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF05AAABB75B805C`
> Repository: ctfs/write-ups-2015
> Original path: backdoor-ctf-2015/exploit/noname/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/backdoor-ctf-2015/exploit/noname/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Backdoor CTF 2015
**Difficulty:** 

## Description

Category: Exploit Points: 200 Author: Amanpreet Singh Difficulty: Solves: 25 Description: Intrestingly enough, even though it was not expected, Chintu found a cool website to play with, though he can't get the flag. Can you? Visit this. Submit the SHA-256 hash of the flag obtained.

## Concept

Category: Exploit Points: 200 Author: Amanpreet Singh Difficulty: Solves: 25 Description: Intrestingly enough, even though it was not expected, Chintu found a cool website to play with, though he can't get the flag. Can you? Visit this. Submit the SHA-256 hash of the flag obtained.

## Objective

Reproduce the documented solution for backdoor CTF 2015: NONAME and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings, file

## Phases

### analysis: Write-up

by polym We are given a Clojure sandbox and have to find the flag and secret of an user named admin. Entering valid clojure code, we can execute several functions, e.g. printing the version: After learning about clojure, we first print the complete namespace to find any suspicious imported functions or namespaces using the all-ns function: We see a namespace named noname.people.admin, so we try to find any variables within this namespace after importing this namespace: Mhh, we can access the var

Documented artifact:
Give me some code:
> (clojure-version)
"1.4.0"

**Expected:** > (all-ns)
[..see all-ns file..]

### analysis: Write-up (command 2)

by polym We are given a Clojure sandbox and have to find the flag and secret of an user named admin. Entering valid clojure code, we can execute several functions, e.g. printing the version: After learning about clojure, we first print the complete namespace to find any suspicious imported functions or namespaces using the all-ns function: We see a namespace named noname.people.admin, so we try to find any variables within this namespace after importing this namespace: Mhh, we can access the var

Documented artifact:
> (require '[noname.people.admin :as adm])
nil
> (adm/flag)
Ma flag is : [REDACTED]
> (adm/secret)
java.lang.IllegalStateException: var: #'noname.people.admin/secret is not public

**Expected:** > (all-ns)
[..see all-ns file..]

### analysis: Write-up (command 3)

by polym We are given a Clojure sandbox and have to find the flag and secret of an user named admin. Entering valid clojure code, we can execute several functions, e.g. printing the version: After learning about clojure, we first print the complete namespace to find any suspicious imported functions or namespaces using the all-ns function: We see a namespace named noname.people.admin, so we try to find any variables within this namespace after importing this namespace: Mhh, we can access the var

Documented artifact:
> (#'adm/secret)
"Ma secret is: [REDACTED]"

**Expected:** > (all-ns)
[..see all-ns file..]

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `backdoor-ctf-2015/exploit/noname/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/backdoor-ctf-2015/exploit/noname/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

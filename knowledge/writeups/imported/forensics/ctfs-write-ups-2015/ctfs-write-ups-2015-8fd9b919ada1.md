# CSAW QUALS 2015: sharpturn-400

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-66E85DBE6EAE83B6`
> Repository: ctfs/write-ups-2015
> Original path: csaw-ctf-2015/forensics/sharpturn-400/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/forensics/sharpturn-400/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CSAW CTF 2015
**Difficulty:** 

## Description

by PLWagner The git repo was crushed because of a material glitch. So the file sharp.cpp had some wrong inputs in it. To find the flag, start with: Next, create a python script to make fit the SHA keys (See the script.py file in the repo). Use the three blobs in order one at the time in the SHA variable of the script and run it. Here's the output for the blob 354ebf392533dce06174f9c8c093036c138935f3 Here's the output for the blob d961f81a588fcfd5e57bbea7e17ddae8a5e61333 Here's the output for the blob f8d0839dd728cb9a723e32058dcc386070d5e3b5 So, to get the flag, the sharp.cpp file needs to have the following: Replace and save the file (You can find the fixed and edited sharp.cpp in the repo).

## Concept

by PLWagner The git repo was crushed because of a material glitch. So the file sharp.cpp had some wrong inputs in it. To find the flag, start with: Next, create a python script to make fit the SHA keys (See the script.py file in the repo). Use the three blobs in order one at the time in the SHA variable of the script and run it. Here's the output for the blob 354ebf392533dce06174f9c8c093036c138935f3 Here's the output for the blob d961f81a588fcfd5e57bbea7e17ddae8a5e61333 Here's the output for the blob f8d0839dd728cb9a723e32058dcc386070d5e3b5 So, to get the flag, the sharp.cpp file needs to have the following: Replace and save the file (You can find the fixed and edited sharp.cpp in the repo).

## Objective

Reproduce the documented solution for CSAW QUALS 2015: sharpturn-400 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file, openssl, git

## Phases

### analysis: Write-up

by PLWagner The git repo was crushed because of a material glitch. So the file sharp.cpp had some wrong inputs in it. To find the flag, start with: Next, create a python script to make fit the SHA keys (See the script.py file in the repo). Use the three blobs in order one at the time in the SHA variable of the script and run it. Here's the output for the blob 354ebf392533dce06174f9c8c093036c138935f3 Here's the output for the blob d961f81a588fcfd5e57bbea7e17ddae8a5e61333 Here's the output for the

```bash
tar xvf sharpturn.tar.xz
cd shrapturn
git fsck
Checking object directories: 100% (256/256), done.
error: sha1 mismatch 354ebf392533dce06174f9c8c093036c138935f3
error: 354ebf392533dce06174f9c8c093036c138935f3: object corrupt or missing
error: sha1 mismatch d961f81a588fcfd5e57bbea7e17ddae8a5e61333
error: d961f81a588fcfd5e57bbea7e17ddae8a5e61333: object corrupt or missing
error: sha1 mismatch f8d0839dd728cb9a723e32058dcc386070d5e3b5
error: f8d0839dd728cb9a723e32058dcc386070d5e3b5: object corrupt or missing
missing blob 354ebf392533dce06174f9c8c093036c138935f3
missing blob f8d0839dd728cb9a723e32058dcc386070d5e3b5
missing blob d961f81a588fcfd5e57bbea7e17ddae8a5e61333
```

**Expected:** output for the blob 354ebf392533dce06174f9c8c093036c138935f3 Here's the output for the blob d961f81a588fcfd5e57bbea7e17ddae8a5e61333 Here's the output for the blob f8d0839dd728cb9a723e32058dcc386070d5e3b5 So, to get the flag, the sharp.

### analysis: Write-up (command 2)

by PLWagner The git repo was crushed because of a material glitch. So the file sharp.cpp had some wrong inputs in it. To find the flag, start with: Next, create a python script to make fit the SHA keys (See the script.py file in the repo). Use the three blobs in order one at the time in the SHA variable of the script and run it. Here's the output for the blob 354ebf392533dce06174f9c8c093036c138935f3 Here's the output for the blob d961f81a588fcfd5e57bbea7e17ddae8a5e61333 Here's the output for the

```bash
VALID! '354ebf392533dce06174f9c8c093036c138935f3'
'blob 520\x00#include \n#include \n#include \n\nusing namespace std;\n\nint main(int argc, char **argv)\n{\n\t(void)argc; (void)argv; //unused\n\n\tstd::string part1;\n\tcout > part1;\n\n\tint64_t part2;\n\tcout > part2;\n\n\tstd::string part3;\n\tcout > part3;\n\n\tstd::string part4;\n\tcout > part4;\n\n\treturn 0;\n}\n\n'
```

**Expected:** output for the blob 354ebf392533dce06174f9c8c093036c138935f3 Here's the output for the blob d961f81a588fcfd5e57bbea7e17ddae8a5e61333 Here's the output for the blob f8d0839dd728cb9a723e32058dcc386070d5e3b5 So, to get the flag, the sharp.

### analysis: Write-up (command 3)

by PLWagner The git repo was crushed because of a material glitch. So the file sharp.cpp had some wrong inputs in it. To find the flag, start with: Next, create a python script to make fit the SHA keys (See the script.py file in the repo). Use the three blobs in order one at the time in the SHA variable of the script and run it. Here's the output for the blob 354ebf392533dce06174f9c8c093036c138935f3 Here's the output for the blob d961f81a588fcfd5e57bbea7e17ddae8a5e61333 Here's the output for the

```bash
VALID! 'd961f81a588fcfd5e57bbea7e17ddae8a5e61333'
'blob 806\x00#include \n#include \n#include \n\nusing namespace std;\n\nint main(int argc, char **argv)\n{\n\t(void)argc; (void)argv; //unused\n\n\tstd::string part1;\n\tcout > part1;\n\n\tint64_t part2;\n\tcout > part2;\n\n\tstd::string part3;\n\tcout > part3;\n\n\tstd::string part4;\n\tcout > part4;\n\n\tuint64_t first, second;\n\tcout > first;\n\tcin >> second;\n\n\tuint64_t factor1, factor2;\n\tif (first < second)\n\t{\n\t\tfactor1 = first;\n\t\tfactor2 = second;\n\t}\n\telse\n\t{\n\t\tfactor1 = second;\n\t\tfactor2 = first;\n\t}\n\n\treturn 0;\n}\n\n'
```

**Expected:** output for the blob 354ebf392533dce06174f9c8c093036c138935f3 Here's the output for the blob d961f81a588fcfd5e57bbea7e17ddae8a5e61333 Here's the output for the blob f8d0839dd728cb9a723e32058dcc386070d5e3b5 So, to get the flag, the sharp.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `csaw-ctf-2015/forensics/sharpturn-400/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/forensics/sharpturn-400/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

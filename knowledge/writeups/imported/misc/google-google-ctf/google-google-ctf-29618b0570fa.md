# misc npc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C45E49E43D470163`
> Repository: google/google-ctf
> Original path: 2023/quals/misc-npc/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/misc-npc/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023
**Difficulty:** 

## Description

This is an implementation of: We take some NPC problem (say: Hamiltonian path, with letters on the edges) and say that the password is the solution to this problem, but also a valid sentence in English. The combination of the two constraints makes the problem space small enough to search efficiently and find the password. I think we can do this with most of the NPC problems (e.g. SAT should be doable, SUBSET-SUM as well), so if there is one that we would like to pick I can think about phrasing it in this way :) The word list is the words used in US constitution from a public domain word list set (https://www.gutenberg.org/ebooks/3201), specifically https://www.gutenberg.org/files/3201/files/USACONST.TXT. All the scripts are using pyrage library for encrypting files. The easiest way to get it is with pip (python -m pip install pyrage), here is how to do it in a virtual environment on a Cl

## Concept

This is an implementation of: We take some NPC problem (say: Hamiltonian path, with letters on the edges) and say that the password is the solution to this problem, but also a valid sentence in English. The combination of the two constraints makes the problem space small enough to search efficiently and find the password. I think we can do this with most of the NPC problems (e.g. SAT should be doable, SUBSET-SUM as well), so if there is one that we would like to pick I can think about phrasing it in this way :) The word list is the words used in US constitution from a public domain word list set (https://www.gutenberg.org/ebooks/3201), specifically https://www.gutenberg.org/files/3201/files/USACONST.TXT. All the scripts are using pyrage library for encrypting files. The easiest way to get it is with pip (python -m pip install pyrage), here is how to do it in a virtual environment on a Cl

## Objective

Reproduce the documented solution for misc npc and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
# Workaround for https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=1026268
$ sudo apt-get install python3-venv

# Create a virtual env:
$ python3 -m venv /tmp/sandbox

# Activate the virtual env in this shell:
$ source /tmp/sandbox/bin/activate

# Install pyrage in the virtual env:
$ python3 -m pip install pyrage

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python3 encrypt.py 5 '<REDACTED_FLAG>'
Your secret is now inside password-protected file secret.age.
Use the password standardwatersigngivenchosen to access it.
In case you forgot the password, maybe hint.dot will help your memory.

# This is the rendered hint: https://graphviz.corp.google.com/image?graph_id=275ed3225b5a97dd70d98381217b1d65
# (this does not get printed, I included it here as a comment for convenience).

python3 -c 'import pyrage.passphrase; print(pyrage.passphrase.decrypt(open("secret.age", "rb").read(), "standardwatersigngivenchosen").decode("utf-8"))'
<REDACTED_FLAG>

python3 solver.py
Trying 0th password: <REDACTED_SECRET>
Trying 1th password: <REDACTED_SECRET>
Trying 2th password: <REDACTED_SECRET>
Trying 3th password: <REDACTED_SECRET>
Trying 4th password: <REDACTED_SECRET>
Trying 5th password: <REDACTED_SECRET>
Trying 6th password: <REDACTED_SECRET>
Trying 7th password: <REDACTED_SECRET>
Trying 8th password: <REDACTED_SECRET>
Trying 9th password: <REDACTED_SECRET>
Trying 10th password: <REDACTED_SECRET>
Trying 11th password: <REDACTED_SECRET>

The password was standardwatersigngivenchosen
The secret is: <REDACTED_FLAG>

python3 less_brute_force.py
(doesn't finish anytime soon)

python3 brute_force.py
(doesn't finish anytime soon)
```

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/misc-npc/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/misc-npc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

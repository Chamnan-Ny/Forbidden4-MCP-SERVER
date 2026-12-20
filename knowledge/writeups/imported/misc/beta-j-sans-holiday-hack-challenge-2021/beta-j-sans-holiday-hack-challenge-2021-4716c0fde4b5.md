# OBJECTIVE 8 - Kerberoasting on an Open Fire

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D70510D8E8D643B`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2021
> Original path: OBJECTIVE 08 - Kerberoasting on an Open Fire.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2021/blob/c4aa4494b21d750b8922b0385edba9eb388ec02b/OBJECTIVE%2008%20-%20Kerberoasting%20on%20an%20Open%20Fire.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** SANS Holiday Hack Challenge 2021
**Difficulty:** 

## Description

Obtain the secret sleigh research document from a host on the Elf University domain. What is the first secret ingredient Santa urges each elf and reindeer to consider for a wonderful holiday season? Start by registering as a student on the ElfU Portal. Find Eve Snowshoes in Santa's office for hints..

## Concept

Obtain the secret sleigh research document from a host on the Elf University domain. What is the first secret ingredient Santa urges each elf and reindeer to consider for a wonderful holiday season? Start by registering as a student on the ElfU Portal. Find Eve Snowshoes in Santa's office for hints..

## Objective

Reproduce the documented solution for OBJECTIVE 8 - Kerberoasting on an Open Fire and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- PROCEDURE : (command 3)

## Tools

nmap, python, file, hashcat, smbclient, impacket, bloodhound

## Phases

### analysis: PROCEDURE :

We start off this one by registering at the elfu registration portal and we are given a username, password and server address and instructed to ssh to it on port 2222. We are then met by a menu screen which only accepts 1 or e as keyboard inputs. 1 brings up a list of grades and e exits the program any other keypress doesn’t appear to do anything. After hours and hours and hours of trying different combinations, I discovered that Ctrl+D exits to a Python prompt – well I wish I’d tried that earli

```python
>>> import subprocess
>>> out, err = subprocess.Popen(['bash', '-l'], env={}).communicate()
```

**Expected:** $ cewl -m 7 -w custom_wordlist.txt –with-numbers https://register.elfu.org/register
...
$ rpcclient -U elfu_svc {target_ip} -c netshareenum

### analysis: PROCEDURE : (command 2)

We start off this one by registering at the elfu registration portal and we are given a username, password and server address and instructed to ssh to it on port 2222. We are then met by a menu screen which only accepts 1 or e as keyboard inputs. 1 brings up a list of grades and e exits the program any other keypress doesn’t appear to do anything. After hours and hours and hours of trying different combinations, I discovered that Ctrl+D exits to a Python prompt – well I wish I’d tried that earli

```python
> Scp -P 2222 GetUserSPNs.py username@grades.elfu.org:
```

**Expected:** $ cewl -m 7 -w custom_wordlist.txt –with-numbers https://register.elfu.org/register
...
$ rpcclient -U elfu_svc {target_ip} -c netshareenum

### analysis: PROCEDURE : (command 3)

We start off this one by registering at the elfu registration portal and we are given a username, password and server address and instructed to ssh to it on port 2222. We are then met by a menu screen which only accepts 1 or e as keyboard inputs. 1 brings up a list of grades and e exits the program any other keypress doesn’t appear to do anything. After hours and hours and hours of trying different combinations, I discovered that Ctrl+D exits to a Python prompt – well I wish I’d tried that earli

```bash
Python3 GetUserSPNs.py -outputfile spns.txt -dc-ip {target_ip} elfu.local/username:'Password!' -request
```

**Expected:** $ cewl -m 7 -w custom_wordlist.txt –with-numbers https://register.elfu.org/register
...
$ rpcclient -U elfu_svc {target_ip} -c netshareenum

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2021`
- Path: `OBJECTIVE 08 - Kerberoasting on an Open Fire.md`
- Commit: `c4aa4494b21d750b8922b0385edba9eb388ec02b`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2021/blob/c4aa4494b21d750b8922b0385edba9eb388ec02b/OBJECTIVE%2008%20-%20Kerberoasting%20on%20an%20Open%20Fire.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

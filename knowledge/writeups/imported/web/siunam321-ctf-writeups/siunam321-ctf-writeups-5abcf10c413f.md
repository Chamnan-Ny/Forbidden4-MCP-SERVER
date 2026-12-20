# Pwned1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-07F7B9AD0498B7A7`
> Repository: siunam321/CTF-Writeups
> Original path: Proving-Grounds-Play/Pwned1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Proving-Grounds-Play/Pwned1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Offensive Security's Proving Grounds Play Pwned1 machine, there are tons of stuff that's worth learning! Without further ado, let's dive in.

## Concept

Welcome to my another writeup! In this Offensive Security's Proving Grounds Play Pwned1 machine, there are tons of stuff that's worth learning! Without further ado, let's dive in.

## Objective

Reproduce the documented solution for Pwned1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ariana to selena
- ariana to selena (command 2)

## Tools

gobuster, wget, file, docker

## Phases

### analysis: ariana to selena

There are 3 users in this machine. sudo -l: ariana can run sudo /home/messenger.sh as user selena. messenger.sh: sudo -u selena /home/messenger.sh Since the messenger.sh Bash script accepts anything that we typed, we can abuse the msg varible. We can type bash -i to get a shell that's belong to user selena. But what if we type bash -i? It'll become: Which can be abused for escalate our privilege to selena!

```bash
# Read our input and store it as msg varible
read -p "Enter message for $name :" msg

# Errors will be redirected to /dev/null.
$msg 2> /dev/null
```

### analysis: ariana to selena (command 2)

There are 3 users in this machine. sudo -l: ariana can run sudo /home/messenger.sh as user selena. messenger.sh: sudo -u selena /home/messenger.sh Since the messenger.sh Bash script accepts anything that we typed, we can abuse the msg varible. We can type bash -i to get a shell that's belong to user selena. But what if we type bash -i? It'll become: Which can be abused for escalate our privilege to selena!

```bash
bash -i 2> /dev/null
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Proving-Grounds-Play/Pwned1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Proving-Grounds-Play/Pwned1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

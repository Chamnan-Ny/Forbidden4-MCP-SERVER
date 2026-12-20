# Linux Environment Variables

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44F29B78B1BCD8F5`
> Repository: shishirsub10/hacktricks
> Original path: linux-hardening/linux-environment-variables.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/linux-environment-variables.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The global variables will be inherited by child processes. You can create a global variable for your current session doing: This variable will be accessible by your current sessions and its child processes. You can remove a variable doing:

## Concept

The global variables will be inherited by child processes. You can create a global variable for your current session doing: This variable will be accessible by your current sessions and its child processes. You can remove a variable doing:

## Objective

Reproduce the documented solution for Linux Environment Variables and recover the flag.

## Prerequisites

- Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twi

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Global variables
- Global variables (command 2)
- Local variables
- HISTFILESIZE

## Tools

python, file

## Phases

### analysis: Global variables

The global variables will be inherited by child processes. You can create a global variable for your current session doing: This variable will be accessible by your current sessions and its child processes. You can remove a variable doing:

```bash
export MYGLOBAL="hello world"
echo $MYGLOBAL #Prints: hello world
```

### analysis: Global variables (command 2)

The global variables will be inherited by child processes. You can create a global variable for your current session doing: This variable will be accessible by your current sessions and its child processes. You can remove a variable doing:

```bash
unset MYGLOBAL
```

### analysis: Local variables

The local variables can only be accessed by the current shell/script.

```bash
LOCAL="my local"
echo $LOCAL
unset LOCAL
```

### analysis: **HISTFILESIZE**

Change the value of this variable to 0, so when you end your session the history file (\~/.bash\_history) will be deleted.

```bash
export HISTFILESIZE=0
```

### analysis: **HISTSIZE**

Change the value of this variable to 0, so when you end your session any command will be added to the history file (\~/.bash\_history).

```bash
export HISTSIZE=0
```

### analysis: http\_proxy & https\_proxy

The processes will use the proxy declared here to connect to internet through http or https.

```bash
export http_proxy="http://{target_ip}:8080"
export https_proxy="http://{target_ip}:8080"
```

### analysis: SSL\_CERT\_FILE & SSL\_CERT\_DIR

The processes will trust the certificates indicated in these env variables.

```bash
export SSL_CERT_FILE=/path/to/ca-bundle.pem
export SSL_CERT_DIR=/path/to/ca-certificates
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `linux-hardening/linux-environment-variables.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/linux-environment-variables.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

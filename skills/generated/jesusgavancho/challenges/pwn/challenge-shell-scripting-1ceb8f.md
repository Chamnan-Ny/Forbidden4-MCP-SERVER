---
id: challenge-shell-scripting-1ceb8f
name: shell scripting
description: Getopts is useful. Create "my_opt.sh". Run. This output is the current username. While Loop and Retrieving Arguments Create “my_while_opt.sh”. while getopts ab: flag do case "${flag}" in a) command1=${OPTARG};; b) command2=${OPTARG};; esac done cmd1=$($command1) echo $cmd1 cmd2=$($command2) echo $cmd2 Run. This output is the current username and current time. ./my_while_opt.sh -awhoami -btime kali real 1111.11s ...
category: pwn
triggers: [shell scripting, general, unknown, shell, scripting]
tools: []
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-497c561d5323
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# shell scripting

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-497c561d5323.json` (`TECH-103F45BC39E873F6`)
**Source validation:** `imported`

## When to use

- shell scripting
- general
- Unknown

## Steps

### 1. Read Text Line by Line

read-text.sh

```bash
#!/bin/bash
while read line
do
    echo $line
done < example.txt
```

### 2. Retrieve Arguments

Getopts is useful. Create "my_opt.sh". Run. This output is the current username. While Loop and Retrieving Arguments Create “my_while_opt.sh”. while getopts ab: flag do case "${flag}" in a) command1=${OPTARG};; b) command2=${OPTARG};; esac done cmd1=$($command1) echo $cmd1 cmd2=$($command2) echo $cmd2 Run. This output is the current username and current time. ./my_while_opt.sh -awhoami -btime kali real 1111.11s ...

```bash
#!/bin/bash

getopts c cmd
echo $cmd
```

**Expected:** output is the current username.

### 3. Retrieve Arguments (command 2)

Getopts is useful. Create "my_opt.sh". Run. This output is the current username. While Loop and Retrieving Arguments Create “my_while_opt.sh”. while getopts ab: flag do case "${flag}" in a) command1=${OPTARG};; b) command2=${OPTARG};; esac done cmd1=$($command1) echo $cmd1 cmd2=$($command2) echo $cmd2 Run. This output is the current username and current time. ./my_while_opt.sh -awhoami -btime kali real 1111.11s ...

```bash
./my_opt.sh -cwhoami
```

**Expected:** output is the current username.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

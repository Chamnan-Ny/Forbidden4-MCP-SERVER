---
id: challenge-linux-environment-variables-29120b
name: Linux Environment Variables
description: The global variables will be inherited by child processes. You can create a global variable for your current session doing: This variable will be accessible by your current sessions and its child processes. You can remove a variable doing:
category: misc
triggers: [linux environment variables, general, unknown, linux, environment, variables]
tools: [python, file]
artifacts: [.pem]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-e9b15acc80af
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Linux Environment Variables

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-e9b15acc80af.json` (`TECH-44F29B78B1BCD8F5`)
**Source validation:** `imported`

## When to use

- Linux Environment Variables
- general
- Unknown

## Steps

### 1. Global variables

The global variables will be inherited by child processes. You can create a global variable for your current session doing: This variable will be accessible by your current sessions and its child processes. You can remove a variable doing:

```bash
export MYGLOBAL="hello world"
echo $MYGLOBAL #Prints: hello world
```

### 2. Global variables (command 2)

The global variables will be inherited by child processes. You can create a global variable for your current session doing: This variable will be accessible by your current sessions and its child processes. You can remove a variable doing:

```bash
unset MYGLOBAL
```

### 3. Local variables

The local variables can only be accessed by the current shell/script.

```bash
LOCAL="my local"
echo $LOCAL
unset LOCAL
```

### 4. **HISTFILESIZE**

Change the value of this variable to 0, so when you end your session the history file (\~/.bash\_history) will be deleted.

```bash
export HISTFILESIZE=0
```

### 5. **HISTSIZE**

Change the value of this variable to 0, so when you end your session any command will be added to the history file (\~/.bash\_history).

```bash
export HISTSIZE=0
```

### 6. http\_proxy & https\_proxy

The processes will use the proxy declared here to connect to internet through http or https.

```bash
export http_proxy="http://{target_ip}:8080"
export https_proxy="http://{target_ip}:8080"
```

### 7. SSL\_CERT\_FILE & SSL\_CERT\_DIR

The processes will trust the certificates indicated in these env variables.

```bash
export SSL_CERT_FILE=/path/to/ca-bundle.pem
export SSL_CERT_DIR=/path/to/ca-certificates
```

## Placeholders to review

`MYGLOBAL`, `HISTFILESIZE`, `HISTSIZE`, `SSL_CERT_FILE`, `SSL_CERT_DIR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

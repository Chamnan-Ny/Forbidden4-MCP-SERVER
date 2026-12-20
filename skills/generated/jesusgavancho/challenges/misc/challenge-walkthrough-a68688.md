---
id: challenge-walkthrough-a68688
name: Walkthrough (e89fe5)
description: 1, port scan 22/tcp ssh 80/tcp http 2,enumerate the web pages In the original page, there is nothing useful even there is no urls. So let's use the ffuf to check these resources. ffuf -u http://{target_ip}/FUZZ -w /usr/share/wordlists/dirb/common.txt But very sad there is nothing useful and no login or other pages. So let's check the sub-domain or virtual machines/hosts. Still very sad, there is no sub-domains. Let's come to original page and use the burp to catch the package of response. From the response content, we find something interesting. X-Powered-By: PHP/8.1.0-dev If there is only PHP
category: misc
triggers: [walkthrough, general, ctf 11]
tools: [ffuf, dirb, burpsuite, file, git]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-a29551caf88b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-a29551caf88b.json` (`TECH-FE5477294D8B2FAD`)
**Source validation:** `imported`

## When to use

- Walkthrough
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** An early release of PHP, the PHP 8.1.0-dev version was released with a backdoor on March 28th 2021, but the backdoor was quickly discovered and removed. If this version of PHP runs on a server, an attacker can execute arbitrary code by sending the User-Agentt header. The following exploit uses the backdoor to provide a pseudo shell ont the host. It would have the backdoor.

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: Matching Defaults entries for james on knife: env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin User james may run the following commands on knife: (root) NOPASSWD: /usr/bin/knife

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: Background Chef is an automation/infrastructure platform: Chef Infra is a powerful automation platform that transforms infrastructure into code. Whether you’re operating in the cloud, on-premises, or in a hybrid environment, Chef Infra automates how infrastructure is configured, deployed, and managed across your network, no matter its size. knife is a command line tool manage Chef. According to the docs, it manages aspects of Chef such as: Nodes Cookbooks and recipes Roles, Environments, and Data Bags Resources within various cloud environments The installation of Chef Infra Client onto nodes Searching of indexed data on the Chef Infra Server

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: Shell It can be used to break out from restricted environments by spawning an interactive system shell. knife exec -E 'exec "/bin/sh"' Sudo If the binary is allowed to run as superuser by sudo, it does not drop the elevated privileges and may be used to access the file system, escalate or maintain privileged access. sudo knife exec -E 'exec "/bin/sh"'

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

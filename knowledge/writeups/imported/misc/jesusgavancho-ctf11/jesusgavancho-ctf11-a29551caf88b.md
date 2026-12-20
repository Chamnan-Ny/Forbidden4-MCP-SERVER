# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FE5477294D8B2FAD`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Knife/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Knife/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

1, port scan 22/tcp ssh 80/tcp http 2,enumerate the web pages In the original page, there is nothing useful even there is no urls. So let's use the ffuf to check these resources. ffuf -u http://{target_ip}/FUZZ -w /usr/share/wordlists/dirb/common.txt But very sad there is nothing useful and no login or other pages. So let's check the sub-domain or virtual machines/hosts. Still very sad, there is no sub-domains. Let's come to original page and use the burp to catch the package of response. From the response content, we find something interesting. X-Powered-By: PHP/8.1.0-dev If there is only PHP/8.1.0 if would not catch my attention. But -dev would be always vulnerable. Thus we can search the exploits about that version of PHP. So of course, we can get the poc https://github.com/flast101/php-8.1.0-dev-backdoor-rce.git Just run the exploit script ,we can get the user shell. 2, get the root

## Concept

1, port scan 22/tcp ssh 80/tcp http 2,enumerate the web pages In the original page, there is nothing useful even there is no urls. So let's use the ffuf to check these resources. ffuf -u http://{target_ip}/FUZZ -w /usr/share/wordlists/dirb/common.txt But very sad there is nothing useful and no login or other pages. So let's check the sub-domain or virtual machines/hosts. Still very sad, there is no sub-domains. Let's come to original page and use the burp to catch the package of response. From the response content, we find something interesting. X-Powered-By: PHP/8.1.0-dev If there is only PHP/8.1.0 if would not catch my attention. But -dev would be always vulnerable. Thus we can search the exploits about that version of PHP. So of course, we can get the poc https://github.com/flast101/php-8.1.0-dev-backdoor-rce.git Just run the exploit script ,we can get the user shell. 2, get the root

## Objective

Reproduce the documented solution for Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

ffuf, dirb, burpsuite, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** An early release of PHP, the PHP 8.1.0-dev version was released with a backdoor on March 28th 2021, but the backdoor was quickly discovered and removed. If this version of PHP runs on a server, an attacker can execute arbitrary code by sending the User-Agentt header. The following exploit uses the backdoor to provide a pseudo shell ont the host.
It would have the backdoor.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Matching Defaults entries for james on knife:
    env_reset, mail_badpass,
    secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin

User james may run the following commands on knife:
    (root) NOPASSWD: /usr/bin/knife

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Background
Chef is an automation/infrastructure platform:

Chef Infra is a powerful automation platform that transforms infrastructure into code. Whether you’re operating in the cloud, on-premises, or in a hybrid environment, Chef Infra automates how infrastructure is configured, deployed, and managed across your network, no matter its size.

knife is a command line tool manage Chef. According to the docs, it manages aspects of Chef such as:

Nodes
Cookbooks and recipes
Roles, Environments, and Data Bags
Resources within various cloud environments
The installation of Chef Infra Client onto nodes
Searching of indexed data on the Chef Infra Server

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
Shell
It can be used to break out from restricted environments by spawning an interactive system shell.

knife exec -E 'exec "/bin/sh"'

Sudo
If the binary is allowed to run as superuser by sudo, it does not drop the elevated privileges and may be used to access the file system, escalate or maintain privileged access.

sudo knife exec -E 'exec "/bin/sh"'

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Knife/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Knife/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

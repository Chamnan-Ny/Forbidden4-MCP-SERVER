# Lookup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F434B3E303EC5678`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/lookup.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/lookup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

The scan reveals a couple open ports, but port 80 is of immediate interest, so we focus on it. Before proceeding, we map the target's IP address to a hostname in the /etc/hosts file: Upon visiting the web page, we encounter a login portal. To proceed, we need valid credentials. Let's identify usernames using a custom Python script generated with ChatGPT: This took a relatively long time to run, but we have found two users: admin and jose. After attempting to brute force the admin account, I ended up brute forcing the password associated with the jose user: When we enter these credentials into the login portal, we get an error because we need to add files.lookup.thm to our /etc/hosts file: Af

## Concept

The scan reveals a couple open ports, but port 80 is of immediate interest, so we focus on it. Before proceeding, we map the target's IP address to a hostname in the /etc/hosts file: Upon visiting the web page, we encounter a login portal. To proceed, we need valid credentials. Let's identify usernames using a custom Python script generated with ChatGPT: This took a relatively long time to run, but we have found two users: admin and jose. After attempting to brute force the admin account, I ended up brute forcing the password associated with the jose user: When we enter these credentials into the login portal, we get an error because we need to add files.lookup.thm to our /etc/hosts file: Af

## Objective

Reproduce the documented solution for Lookup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance We start with an Nmap scan to identify open ports and services:
- Exploitation Knowing the version number is really helpful as we can look for exploits/vulnerabilities associated with this software:

## Tools

nmap, python, file

## Phases

### recon: Reconnaissance We start with an Nmap scan to identify open ports and services:

The scan reveals a couple open ports, but port 80 is of immediate interest, so we focus on it. Before proceeding, we map the target's IP address to a hostname in the /etc/hosts file: Upon visiting the web page, we encounter a login portal. To proceed, we need valid credentials. Let's identify usernames using a custom Python script generated with ChatGPT: This took a relatively long time to run, but we have found two users: admin and jose. After attempting to brute force the admin account, I ende

**Expected:** reveals a couple open ports, but port 80 is of immediate interest, so we focus on it.

### exploitation: Exploitation Knowing the version number is really helpful as we can look for exploits/vulnerabilities associated with this software:

The Metasploit module really stands out. So, let’s start the msfconsole and configure this module: All we need to do is setup the RHOSTS and LHOST and enter run (configure RHOSTS to files.lookup.thm and LHOST to your local IP aka the VPN IP given to you): This creates a Meterpreter session, and as you can see, we are www-data:

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/lookup.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/lookup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

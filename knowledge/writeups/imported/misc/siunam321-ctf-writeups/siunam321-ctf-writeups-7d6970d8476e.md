# Special

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-502D8C65D5A99E8A`
> Repository: siunam321/CTF-Writeups
> Original path: picoCTF-2023/General-Skills/Special/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/General-Skills/Special/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Special and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

file

## Phases

### flag_recovery: Find the flag

In this challenge, we can SSH into the instance machine: Hmm... Looks like we're inside a Bash jail environment! As you can see, it *capitalized* the first character of our commands. Hmm... Can we spawn another shell? Oh... We can't. Based on my experience, we can use $() to execute OS commands: Hmm... Weird. We see some outputs. After some testing, I found the * is doing weird stuff: blargh : not found?? The * is the wildcard character, which reads everything in the current directory. That bein

```bash
Special$ whoami
Whom
sh: 1: Whom: not found
```

**Expected:** ┌[siunam♥earth]-(~/ctf/picoCTF-2023)-[2023.03.16|22:30:34(HKT)]
└> ssh -p 61464 ctf-player@saturn.picoctf.net
The authenticity of host '[saturn.picoctf.net]:61464 ([{target_ip}]:61464)' can't be established.
ED25519 key fingerprint is SHA256:tJ0wuU5yBvNO/FrkHmR9iY36VJClMhKV+Hq2sxqKFmg.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[saturn.picoctf.net]:61464' (ED25519) to the list of known hosts.
ctf-player@saturn.picoctf.net's password: 
<REDACTED_SECRET>
Special$

### flag_recovery: Find the flag (command 2)

In this challenge, we can SSH into the instance machine: Hmm... Looks like we're inside a Bash jail environment! As you can see, it *capitalized* the first character of our commands. Hmm... Can we spawn another shell? Oh... We can't. Based on my experience, we can use $() to execute OS commands: Hmm... Weird. We see some outputs. After some testing, I found the * is doing weird stuff: blargh : not found?? The * is the wildcard character, which reads everything in the current directory. That bein

```bash
Special$ /bin/bash
Why go back to an inferior shell?
```

**Expected:** ┌[siunam♥earth]-(~/ctf/picoCTF-2023)-[2023.03.16|22:30:34(HKT)]
└> ssh -p 61464 ctf-player@saturn.picoctf.net
The authenticity of host '[saturn.picoctf.net]:61464 ([{target_ip}]:61464)' can't be established.
ED25519 key fingerprint is SHA256:tJ0wuU5yBvNO/FrkHmR9iY36VJClMhKV+Hq2sxqKFmg.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[saturn.picoctf.net]:61464' (ED25519) to the list of known hosts.
ctf-player@saturn.picoctf.net's password: 
<REDACTED_SECRET>
Special$

### flag_recovery: Find the flag (command 3)

In this challenge, we can SSH into the instance machine: Hmm... Looks like we're inside a Bash jail environment! As you can see, it *capitalized* the first character of our commands. Hmm... Can we spawn another shell? Oh... We can't. Based on my experience, we can use $() to execute OS commands: Hmm... Weird. We see some outputs. After some testing, I found the * is doing weird stuff: blargh : not found?? The * is the wildcard character, which reads everything in the current directory. That bein

```bash
Special$ $(id)
$(id)
sh: 1: uid=1000(ctf-player): not found
```

**Expected:** ┌[siunam♥earth]-(~/ctf/picoCTF-2023)-[2023.03.16|22:30:34(HKT)]
└> ssh -p 61464 ctf-player@saturn.picoctf.net
The authenticity of host '[saturn.picoctf.net]:61464 ([{target_ip}]:61464)' can't be established.
ED25519 key fingerprint is SHA256:tJ0wuU5yBvNO/FrkHmR9iY36VJClMhKV+Hq2sxqKFmg.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[saturn.picoctf.net]:61464' (ED25519) to the list of known hosts.
ctf-player@saturn.picoctf.net's password: 
<REDACTED_SECRET>
Special$

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoCTF-2023/General-Skills/Special/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/General-Skills/Special/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

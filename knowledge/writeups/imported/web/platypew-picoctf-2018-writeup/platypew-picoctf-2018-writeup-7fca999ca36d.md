# ssh-keyz

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEE5929EA2A3FA6B`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: General Skills/ssh-keyz/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/ssh-keyz/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

As nice as it is to use our webshell, sometimes its helpful to connect directly to our machine. To do so, please add your own public key to ~/.ssh/authorized_keys, using the webshell. The flag is in the ssh banner which will be displayed when you login remotely with ssh to with your username.

## Concept

As nice as it is to use our webshell, sometimes its helpful to connect directly to our machine. To do so, please add your own public key to ~/.ssh/authorized_keys, using the webshell. The flag is in the ssh banner which will be displayed when you login remotely with ssh to with your username.

## Objective

Reproduce the documented solution for ssh-keyz and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Add your public key to _~/.ssh/authorized_keys_. You can generate an RSA key by doing ssh-keygen -t rsa. Public key by default stored at _~/.ssh/id_rsa.pub_. Connect to web shell by doing ssh @2018shell1.picoctf.com

```bash
ssh Platy@2018shell1.picoctf.com
The authenticity of host '2018shell1.picoctf.com ({target_ip})' can't be established.
ECDSA key fingerprint is SHA256:zCX5ip3tx1RMbsJBc70jEazd+gAFzlbC1Q2iDI8LA/k.
Are you sure you want to continue connecting (yes/no)? yes
Warning: Permanently added '2018shell1.picoctf.com,{target_ip}' (ECDSA) to the list of known hosts.
<REDACTED_FLAG>
...
...
...
```

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `General Skills/ssh-keyz/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/ssh-keyz/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

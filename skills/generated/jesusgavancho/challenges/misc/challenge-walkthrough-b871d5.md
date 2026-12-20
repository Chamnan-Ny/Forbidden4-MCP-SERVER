---
id: challenge-walkthrough-b871d5
name: Walkthrough (25635c)
description: 1, Recon Port scan 22/tcp ssh 80/tcp http Page check and web-content enumerate I kicked off a gobuster in the background, but it wouldn’t find anything. I googled the term “Some of the best web shells that you might need”, and the top hit was a nice match: So we guess there are some web-shells created by Xh4H. So we need to find a word list of web-shell's name. https://github.com/TheBinitGhimire/Web-Shells.git Then we can make a wordlist and we can use the gobuster to catch the valid web-shell. gobuster dir -u http://{target_ip}/ -w webshell.txt /smevk.php would be our target. And there is a l
category: misc
triggers: [walkthrough, general, ctf 11]
tools: [gobuster, file, git]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-972b8c7999a7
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

**Source:** `jesusgavancho-ctf11-972b8c7999a7.json` (`TECH-95F3AECFBC89C9E1`)
**Source validation:** `imported`

## When to use

- Walkthrough
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: This site has been owned I have left a backdoor for all the net. FREE INTERNETZZZ - Xh4H -

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: - sysadmin - I have left a tool to practice Lua. I'm sure you know where to find it. Contact me if you have any question.

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: ################################# -------- OWNED BY XH4H --------- - I guess stuff could have been configured better ^^ - #################################

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```bash
ls -la
sudo -l
nano privesc.lua
sudo -u sysadmin /home/sysadmin/luvit privesc.lua
rm privesc.lua
logout
```

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: Matching Defaults entries for webadmin on traceback: env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin User webadmin may run the following commands on traceback: (sysadmin) NOPASSWD: /home/sysadmin/luvit

### 6. Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** uid=1000(webadmin) gid=1000(webadmin) groups=1000(webadmin),24(cdrom),30(dip),46(plugdev),111(lpadmin),112(sambashare)

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

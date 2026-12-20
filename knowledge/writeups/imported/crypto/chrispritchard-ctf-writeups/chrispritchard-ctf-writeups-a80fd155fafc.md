# Basic Pentesting

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4C595243EC8B7761`
> Repository: ChrisPritchard/ctf-writeups
> Original path: tryhackme-rooms/basicpentestingjt.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/basicpentestingjt.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Initial nmap revealed: Nikto on the website revealed a /development listable directory, with a couple of text files. One specified 'J' had a weak password. I did a enum4linix -US over the smb shares and got the username 'jan' from a text file.

## Concept

Initial nmap revealed: Nikto on the website revealed a /development listable directory, with a couple of text files. One specified 'J' had a weak password. I did a enum4linix -US over the smb shares and got the username 'jan' from a text file.

## Objective

Reproduce the documented solution for Basic Pentesting and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- recon
- sudo and victory
- sudo and victory (command 2)

## Tools

nmap, nikto, python, file, john, hydra, dig

## Phases

### recon: recon

Initial nmap revealed: Nikto on the website revealed a /development listable directory, with a couple of text files. One specified 'J' had a weak password. I did a enum4linix -US over the smb shares and got the username 'jan' from a text file.

**Expected:** tarting Nmap 7.80 ( https://nmap.org ) at 2020-04-29 23:40 UTC
Nmap scan report for ip-10-10-48-183.eu-west-1.compute.internal ({target_ip})
Host is up (0.00088s latency).
Not shown: 994 closed ports
PORT     STATE SERVICE
22/tcp   open  ssh
80/tcp   open  http
139/tcp  open  netbios-ssn
445/tcp  open  microsoft-ds
8009/tcp open  ajp13
8080/tcp open  http-proxy
MAC Address: 02:70:FE:84:BB:CE (Unknown)

Nmap done: 1 IP address (1 host up) scanned in 0.22 seconds

### privilege_escalation: sudo and victory

I connected to the machine as kay, then tried sudo -l. The password on the box wasn't beeswax unfortunately, but I remembered from the enumeration above that pass.bak was in kay's home folder. Sure enough that contained heresareallystrongpasswordthatfollowsthepasswordpolicy$$. With that and sudo -l I got: So RIP basically. Sudo -i made me root, and then the root flag was:

Documented artifact:
Matching Defaults entries for kay on basic2:
    env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin

User kay may run the following commands on basic2:
    (ALL : ALL) ALL

### privilege_escalation: sudo and victory (command 2)

I connected to the machine as kay, then tried sudo -l. The password on the box wasn't beeswax unfortunately, but I remembered from the enumeration above that pass.bak was in kay's home folder. Sure enough that contained heresareallystrongpasswordthatfollowsthepasswordpolicy$$. With that and sudo -l I got: So RIP basically. Sudo -i made me root, and then the root flag was:

Documented artifact:
Congratulations! You've completed this challenge. There are two ways (that I'm aware of) to gain
a shell, and two ways to privesc. I encourage you to find them all!

If you're in the target audience (newcomers to pentesting), I hope you learned something. A few
takeaways from this challenge should be that every little bit of information you can find can be
valuable, but sometimes you'll need to find several different pieces of information and combine
them to make them useful. Enumeration is key! Also, sometimes it's not as easy as just finding
an obviously outdated, vulnerable service right away with a port scan (unlike the first entry
in this series). Usually you'll have to dig deeper to find things that aren't as obvious, and
therefore might've been overlooked by administrators.

Thanks for taking the time to solve this VM. If you choose to create a writeup, I hope you'll send
me a link! I can be reached at josiah@vt.edu. If you've got questions or feedback, please reach
out to me.

Happy hacking!

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `tryhackme-rooms/basicpentestingjt.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/basicpentestingjt.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

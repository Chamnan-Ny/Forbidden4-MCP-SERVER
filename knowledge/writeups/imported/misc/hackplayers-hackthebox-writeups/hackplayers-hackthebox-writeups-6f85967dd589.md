# Write up Cache

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-278072217154FF39`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Cache/IceL0rd-Cache.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Cache/IceL0rd-Cache.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

I added the IP of Cache machine to my /etc/hosts I went to the web page I found 2 web pages: http://cache.htb/author.html http://cache.htb/login.html But this login page was a rabbit hole, I tried several SQL injections on this login page but none didn’t work. I used the tool cewl, in order to brute force a subdomain. I used cewl for home page, author page and login page to generate as much words as possible cewl http://cache.htb/author.html > sub-domain-bruteforce cewl http://cache.htb/login.html >> sub-domain-bruteforce cewl http://cache.htb/ >> sub-domain-bruteforce

## Concept

I added the IP of Cache machine to my /etc/hosts I went to the web page I found 2 web pages: http://cache.htb/author.html http://cache.htb/login.html But this login page was a rabbit hole, I tried several SQL injections on this login page but none didn’t work. I used the tool cewl, in order to brute force a subdomain. I used cewl for home page, author page and login page to generate as much words as possible cewl http://cache.htb/author.html > sub-domain-bruteforce cewl http://cache.htb/login.html >> sub-domain-bruteforce cewl http://cache.htb/ >> sub-domain-bruteforce

## Objective

Reproduce the documented solution for Write up Cache and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation To User Luffy
- Post-Exploitation

## Tools

nmap, gobuster, burpsuite, sqlmap, file, john, docker

## Phases

### exploitation: Exploitation

By reading the resource(show above) I found that we can register in /portal. According to the exploit, we just need to give some input then click on register. Then we see this error: Now we just click on register and we see the following page: http://hms.htb/portal/account/register.php After this we go to the following URL: http://hms.htb/portal/add_edit_event_user.php now we need to add: ?eid=1 The URL will be: hms.htb/portal/add_edit_event_user.php?eid=1 Now we see an SQL error. I intercepted

**Expected:** show above) I found that we can register in /portal.

### exploitation: Exploitation To User Luffy

Now that we have access to the system, we can enumerate the system in order to get user-level access to the system. After some basic enumeration, I found that there is SQL and Memcached running on the system. ss -nlt Resource: https://www.hackingarticles.in/penetration-testing-on-memcached-server/ Dumping all the keys present in a slab. Stats cachedump 1 0 In order to get the credentials, we need to run these 2 commands: get user get passwd The credentials for the user Luffy are: Luffy: 0n3_p1ec

### exploitation: Post-Exploitation

We can see that luffy is in a docker group. Id Resource: https://gtfobins.github.io/gtfobins/docker/ In order to mount a valid image. We first need to check which docker image is on the system. docker images Now we know that ‘ubuntu’ is a valid docker image. And we can mount the image and we are root. docker run -v /:/mnt --rm -it ubuntu chroot /mnt bash root:$6$bWa.Lbnz$k0KbMyNbdOQRcY5pWuHM2bfkF5ek8c0CTNsi00qFHmp04NqcefCsIXZTdJgqTo Rar5zcEk5k8KFhbIomGB3Kb/:18178:0:99999:7:::

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Cache/IceL0rd-Cache.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Cache/IceL0rd-Cache.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

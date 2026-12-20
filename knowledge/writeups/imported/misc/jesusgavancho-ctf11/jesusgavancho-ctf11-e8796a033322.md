# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44116836A81016ED`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Irked/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Irked/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF 11
**Difficulty:** 

## Description

1, Recon From port 80, we could not find anything useful. We can use HexChat or irssi to check what is going on here. We get the version of Unreal {target_ip} By searching that exploits ,we found UnrealIRCd {target_ip} Backdoor https://github.com/Ranger11Danger/UnrealIRCd-{target_ip}-Backdoor.git Just change the script and run it, then we can get the shell as ircd 2, shell as djmardov when I come to /home/djmardov, I want to check the user.txt, but we did not have the permission to open it. When I see the steg , I would use the tool steghide. And I only have the image of index page to crack, so I would try it. We get the password Kab6h+m+bbp2J:HG Then we can use ssh to login. 3, shell as root when I want to check sudo -l, I find there is no command sudo So I continue to check id to find something useful uid=1000(djmardov) gid=1000(djmardov) groups=1000(djmardov),24(cdrom),25(floppy),29(a

## Concept

1, Recon From port 80, we could not find anything useful. We can use HexChat or irssi to check what is going on here. We get the version of Unreal {target_ip} By searching that exploits ,we found UnrealIRCd {target_ip} Backdoor https://github.com/Ranger11Danger/UnrealIRCd-{target_ip}-Backdoor.git Just change the script and run it, then we can get the shell as ircd 2, shell as djmardov when I come to /home/djmardov, I want to check the user.txt, but we did not have the permission to open it. When I see the steg , I would use the tool steghide. And I only have the image of index page to crack, so I would try it. We get the password Kab6h+m+bbp2J:HG Then we can use ssh to login. 3, shell as root when I want to check sudo -l, I find there is no command sudo So I continue to check id to find something useful uid=1000(djmardov) gid=1000(djmardov) groups=1000(djmardov),24(cdrom),25(floppy),29(a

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

file, steghide, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT      STATE SERVICE VERSION
22/tcp    open  ssh     OpenSSH 6.7p1 Debian 5+deb8u4 (protocol 2.0)
| ssh-hostkey: 
|   1024 6a:5d:f5:bd:cf:83:78:b6:75:31:9b:dc:79:c5:fd:ad (DSA)
|   2048 75:2e:66:bf:b9:3c:cc:f7:7e:84:8a:8b:f0:81:02:33 (RSA)
|   256 c8:a3:a2:5e:34:9a:c4:9b:90:53:f7:50:bf:ea:25:3b (ECDSA)
|_  256 8d:1b:43:c7:d0:1a:4c:05:cf:82:ed:c1:01:63:a2:0c (ED25519)
80/tcp    open  http    Apache httpd 2.4.10 ((Debian))
|_http-server-header: Apache/2.4.10 (Debian)
|_http-title: Site doesn't have a title (text/html).
111/tcp   open  rpcbind 2-4 (RPC #100000)
| rpcinfo: 
|   program version    port/proto  service
|   100000  2,3,4        111/tcp   rpcbind
|   100000  2,3,4        111/udp   rpcbind
|   100000  3,4          111/tcp6  rpcbind
|   100000  3,4          111/udp6  rpcbind
|   100024  1          38453/udp6  status
|   100024  1          50987/tcp   status
|   100024  1          53651/udp   status
|_  100024  1          56239/tcp6  status
6697/tcp  open  irc     UnrealIRCd
8067/tcp  open  irc     UnrealIRCd
50987/tcp open  status  1 (RPC #100024)
65534/tcp open  irc     UnrealIRCd

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** IRC
IRC（英语：Internet Relay Chat，直译：因特网中继聊天）是一种应用层的协议。其主要用于群体聊天，但同样也可以用于个人对个人的聊天。IRC使用的服务器端口有6667（明文传输，如irc://irc.libera.chat）、6697（SSL加密传输，如ircs://irc.libera.chat:6697）等。

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Your host is irked.htb, running version Unreal3.2.8.1
02:42 -!- This server was created Mon May 14 2018 at 13:12:50 EDT
02:42 -!- irked.htb Unreal3.2.8.1 iowghraAsORTVSxNCWqBzvdHtGp 
          lvhopsmntikrRcaqOALQbSeIKVfMCuzNTGj

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Super elite steg backup pw
UPupDOWNdownLRlrBAbaSSss

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** extract - I want to extract data
-sf irked.jpg - give the file to extract from
-p - passphrase

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
djmardov@irked:/dev/shm$ viewuser 
This application is being devleoped to set and test user permissions
It is still being actively developed
(unknown) :0           2019-04-03 06:34 (:0)
djmardov pts/2        2019-04-04 09:01 ({target_ip})
sh: 1: /tmp/listusers: not found

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Irked/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Irked/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

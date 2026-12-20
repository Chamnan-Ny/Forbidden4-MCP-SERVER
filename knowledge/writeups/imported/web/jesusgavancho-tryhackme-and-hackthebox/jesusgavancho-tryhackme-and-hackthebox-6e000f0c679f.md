# Tokyo Ghoul

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E0EF601E3B24A641`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Tokyo Ghoul.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Tokyo%20Ghoul.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Unknown
**Difficulty:** 

## Description

Start Machine This room took a lot of inspiration from psychobreak , and it is based on Tokyo Ghoul anime. Alert: This room can contain some spoilers 'only s1 and s2 ' so if you are interested to watch the anime, wait till you finish the anime and come back to do the room The machine will take some time, just go grab some water or make a coffee. This room contains some non-pg13 elements in the form of narrative descriptions. Please proceed only at your own comfort level. Answer the questions below _Read the above_ Completed Deploy the machine Completed

## Concept

Start Machine This room took a lot of inspiration from psychobreak , and it is based on Tokyo Ghoul anime. Alert: This room can contain some spoilers 'only s1 and s2 ' so if you are interested to watch the anime, wait till you finish the anime and come back to do the room The machine will take some time, just go grab some water or make a coffee. This room contains some non-pg13 elements in the form of narrative descriptions. Please proceed only at your own comfort level. Answer the questions below _Read the above_ Completed Deploy the machine Completed

## Objective

Reproduce the documented solution for Tokyo Ghoul and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Where am i ?
- Planning to escape
- What Rize is trying to say?
- Fight Jason

## Tools

nmap, gobuster, python, strings, file, steghide, john, cyberchef, dcode

## Phases

### analysis: Where am i ?

Let's do some scanning . Answer the questions below Use nmap to scan all ports Completed How many ports are open ? 3* What is the OS used ? Ubuntu*

**Expected:** ┌──(witty㉿kali)-[~/Downloads/Rooms/gau]
└─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A -Pn
.----. .-. .-. .----..---.  .----. .---.   .--.  .-. .-.
| {}  }| { } |{ {__ {_   _}{ {__  /  ___} / {} \ |  `| |
| .-. \| {_} |.-._} } | |  .-._} }\     }/  /\  \| |\  |
`-' `-'`-----'`----'  `-'  `----'  `---' `-'  `-'`-' `-'
The Modern Day Port Scanner.
________________________________________
: https://discord.gg/GFrQsGy           :
: https://github.com/RustScan/RustScan :
 --------------------------------------
Nmap? More like slowmap.🐢

[~] The config file is expected to be at "/home/witty/.rustscan.toml"
[~] Automatically increasing ulimit value to 5500.
[!] File limit is lower than default batch size. Consider upping with --ulimit. May cause harm to sensitive servers
Open {target_ip}:21
Open {target_ip}:22
Open {target_ip}:80
[~] Starting Script(s)
[>] Script to be run Some("nmap -vvv -p {{port}} {{ip}}")

Host discovery disabled (-Pn). All addresses will be marked 'up'

### analysis: Planning to escape

Try to look around any thing would be useful . Answer the questions below Did you find the note that the others ghouls gave you? where did you find it ? just inspect jasonroom.html* What is the key for Rize executable? kamishiro* Use a tool to get the other note from Rize . Touka said one time something about steg... stog? and hidding things i can't remember Completed

**Expected:** view-source:http://{target_ip}/jasonroom.html

I see the problem I was using Cloudflare Warp 🤣

ftp> mget *
mget need_to_talk [anpqy?]? y
229 Entering Extended Passive Mode (|||45528|)
150 Opening BINARY mode data connection for need_to_talk (17488 bytes).
100% |***********************************| 17488       89.67 KiB/s    00:00 ETA
226 Transfer complete.
17488 bytes received in 00:00 (45.22 KiB/s)
mget rize_and_kaneki.jpg [anpqy?]? y
229 Entering Extended Passive Mode (|||46330|)
150 Opening BINARY mode data connection for rize_and_kaneki.jpg (46674 bytes).
100% |***********************************| 46674      120.55 KiB/s    00:00 ETA
226 Transfer complete.
46674 bytes received in 00:00 (79.52 KiB/s)

┌──(witty㉿kali)-[~/Downloads/wappylyzer]
└─$ file need_to_talk    
need_

### analysis: What Rize is trying to say?

You should help me , i can't support pain aghhhhhhh Answer the questions below What the message mean did you understand it ? what it says? encoding?encoding?encoding?encoding?encoding?encoding?encoding?encoding?encoding? cyber chef????????????????? d1r3c70ry_center* Can you see the weakness in the dark ? no ? just search what you can't do the moon walk? What did you find something ? crack it Completed what is rize username ? kamishiro* what is rize password ? You can call john for help password1

**Expected:** view-source:http://{target_ip}/d1r3c70ry_center/

 Scan me scan me scan all my ideas aaaaahhhhhhhh 

┌──(witty㉿kali)-[~/Downloads/wappylyzer]
└─$ gobuster -t 64 dir -e -k -u http://{target_ip}/d1r3c70ry_center/ -w /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt
===============================================================
Gobuster v3.4
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
[+] Url:                     http://{target_ip}/d1r3c70ry_center/
[+] Method:                  GET
[+] Threads:                 64
[+] Wordlist:                /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt
[+] Negative Status codes:   404
[+] User Agent:              gobuster/3.4
[+] Expanded:                true
[+] Timeout:                 10s
===============================================================
2023/02/23 13:22:28 Starting gobuster in directory enumeration mode
=============

### analysis: Fight Jason

Finnaly i got Rize kagune help me fight Jason and get root . Answer the questions below user.txt <REDACTED_HASH>* root.txt <REDACTED_HASH>*

**Expected:** ┌──(witty㉿kali)-[~/Downloads/wappylyzer]
└─$ ssh kamishiro@{target_ip}
kamishiro@{target_ip}'s password: 
<REDACTED_SECRET> to Ubuntu 16.04.7 LTS (GNU/Linux 4.4.0-197-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

This system is built by the Bento project by Chef Software
More information can be found at https://github.com/chef/bento

The programs included with the Ubuntu system are free software;
the exact distribution terms for each program are described in the
individual files in /usr/share/doc/*/copyright.

Ubuntu comes with ABSOLUTELY NO WARRANTY, to the extent permitted by
applicable law.

The programs included with the Ubuntu system are free software;
the exact distribution terms for each program are described in the
individual files in /usr/share/doc/*/copyright.

Ubuntu comes with ABSOLUTELY NO WARRANTY, to the extent permitted by
applicable law.

Last login: Sat Jan 23

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Tokyo Ghoul.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Tokyo%20Ghoul.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

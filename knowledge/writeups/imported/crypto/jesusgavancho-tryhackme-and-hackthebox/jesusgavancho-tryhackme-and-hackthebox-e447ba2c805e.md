# Scripting

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CAA41892455EBA45`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Scripting.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Scripting.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

This file has been base64 encoded 50 times - write a script to retrieve the flag. Here is the general process to do this: read input from the file use function to decode the file do process in a loop Try do this in both Bash and Python! What is the final string? HackBack2019=*

## Concept

This file has been base64 encoded 50 times - write a script to retrieve the flag. Here is the general process to do this: read input from the file use function to decode the file do process in a loop Try do this in both Bash and Python! What is the final string? HackBack2019=*

## Objective

Reproduce the documented solution for Scripting and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- [Easy] Base64
- [Medium] Gotta Catch em All
- [Hard] Encrypted Server Chit Chat

## Tools

nmap, python, strings, file, cyberchef, docker

## Phases

### analysis: [Easy] Base64

This file has been base64 encoded 50 times - write a script to retrieve the flag. Here is the general process to do this: read input from the file use function to decode the file do process in a loop Try do this in both Bash and Python! What is the final string? HackBack2019=*

```text
download the task 30 mb b64 encoded 50 times

with cyberchef takes a lot time ... so create a python script

┌──(kali㉿kali)-[~/scripting]
└─$ nano b64.py   
                                                                                     
┌──(kali㉿kali)-[~/scripting]
└─$ cat b64.py
import base64

#Open file
with open('b64.txt') as f:
        msg = f.read()

#Decode 50 times
for _ in range(50):
        msg = base64.b64decode(msg)

print(f"Th flag is: {msg.decode('utf8')}")
                                                                                     
┌──(kali㉿kali)-[~/scripting]
└─$ python3 b64.py
Th flag is: HackBack2019=
```

### analysis: [Medium] Gotta Catch em All

You need to write a script that connects to this webserver on the correct port, do an operation on a number and then move onto the next port. Start your original number at 0. The format is: operation, number, next port. For example the website might display, add 900 3212 which would be: add 900 and move onto port 3212. Then if it was minus 212 3499, you'd minus 212 (from the previous number which was 900) and move onto the next port 3499 Do this until you the page response is STOP (or you hit po

**Expected:** ┌──(kali㉿kali)-[~/Downloads]
└─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A
.----. .-. .-. .----..---.  .----. .---.   .--.  .-. .-.
| {}  }| { } |{ {__ {_   _}{ {__  /  ___} / {} \ |  `| |
| .-. \| {_} |.-._} } | |  .-._} }\     }/  /\  \| |\  |
`-' `-'`-----'`----'  `-'  `----'  `---' `-'  `-'`-' `-'
The Modern Day Port Scanner.
________________________________________
: https://discord.gg/GFrQsGy           :
: https://github.com/RustScan/RustScan :
 --------------------------------------
Please contribute more quotes to our GitHub https://github.com/rustscan/rustscan

[~] The config file is expected to be at "/home/kali/.rustscan.toml"
[~] Automatically increasing ulimit value to 5500.
[!] File limit is lower than default batch size. Consider upping with --ulimit. May cause harm to sensitive servers
Open {target_ip}:22
Open {target_ip}:3010
[~] Starting Script(s)
[>] Script to be run Some("nmap -vvv -p {{port}} {{ip}}")

[~] Starting Nmap 7.93 ( https://nmap.org ) at 20

### analysis: [Hard] Encrypted Server Chit Chat

The VM you have to connect to has a UDP server running on port 4000. Once connected to this UDP server, send a UDP message with the payload "hello" to receive more information. You will find some sort of encryption(using the AES-GCM cipher). Using the information from the server, write a script to retrieve the flag. Here are some useful thingsto keep in mind: sending and receiving data over a network is done in bytes the PyCA encryption library and functions takes its inputs as bytes AES GCM sen

**Expected:** ┌──(kali㉿kali)-[~/Downloads]
└─$ ping {target_ip}
PING {target_ip} ({target_ip}) 56(84) bytes of data.
64 bytes from {target_ip}: icmp_seq=1 ttl=252 time=469 ms
64 bytes from {target_ip}: icmp_seq=2 ttl=252 time=354 ms
64 bytes from {target_ip}: icmp_seq=3 ttl=252 time=318 ms
64 bytes from {target_ip}: icmp_seq=4 ttl=252 time=323 ms
^C
--- {target_ip} ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3010ms
rtt min/avg/max/mdev = 318.219/365.927/468.784/60.923 ms

prolly a windows machine

┌──(kali㉿kali)-[~/Downloads]
└─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A
.----. .-. .-. .----..---.  .----. .---.   .--.  .-. .-.
| {}  }| { } |{ {__ {_   _}{ {__  /  ___} / {} \ |  `| |
| .-. \| {_} |.-._} } | |  .-._} }\     }/  /\  \| |\  |
`-' `-'`-----'`----'  `-'  `----'  `---' `-'  `-'`-' `-'
The Modern Day Port Scanner.
________________________________________
: https://discord.gg/GFrQsGy           :
: https://github.com/RustScan/RustSc

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Scripting.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Scripting.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

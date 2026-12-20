# The Return of the Yeti Writeup - Video Replay of Encrypted RDP Sessions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2334ABACA3477757`
> Repository: beta-j/TryHackMe-Rooms
> Original path: AoC 2023 - SideQuest 1 - The Return of the Yeti.md
> Source: https://github.com/beta-j/TryHackMe-Rooms/blob/707f177b673d11324a9bc8e60c237284d4c428b1/AoC%202023%20-%20SideQuest%201%20-%20The%20Return%20of%20the%20Yeti.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** AoC 2023 SideQuest 1 The Return Of The Yeti.md
**Difficulty:** 

## Description

What's the name of the WiFi network in the PCAP? What's the password to access the WiFi network? What suspicious tool is used by the attacker to extract a juicy file from the server? What is the case number assigned by the CyberPolice to the issues reported by McSkidy? What is the content of the yetikey1.txt file?

## Concept

What's the name of the WiFi network in the PCAP? What's the password to access the WiFi network? What suspicious tool is used by the attacker to extract a juicy file from the server? What is the case number assigned by the CyberPolice to the issues reported by McSkidy? What is the content of the yetikey1.txt file?

## Objective

What's the name of the WiFi network in the PCAP? What's the password to access the WiFi network? What suspicious tool is used by the attacker to extract a juicy file from the server? What is the case number assigned by the CyberPolice to the issues reported by McSkidy? What is the content of the yetikey1.txt file?

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 1 - Retrieving the WiFi SSID
- Part 2 - Retrieving the WiFi Password
- Part 3 - Decrypting and Analysing WiFi Traffic
- Part 4 - Decrypting and Replaying a RDP Session

## Tools

wget, python, file, wireshark, tcpdump, hashcat, openssl, cyberchef, git, docker

## Phases

### analysis: Part 1 - Retrieving the WiFi SSID

For the time being we can't see much - as most of the traffic is encrypted - but we can start working towards answering the first couple of questions. Aircrack-NG is an excellent tool for this. it comes pre-installed with Kali Linux distributions and can be used to analyse network captures and extract valuable information about wifi networks. However, Aircrack-NG does not accept PCAPNG files as its input (yet) - so first we need to convert our PCAPNG to a regular PCAP by going to File -> Save As

```bash
aircrack-ng VanSpy.pcap
Reading packets, please wait...
Opening VanSpy.pcap
Read 45243 packets.

   #  BSSID              ESSID                     Encryption

   1  22:C7:12:C7:E2:35  FreeWifiBFC               WPA (1 handshake)

Choosing first network as target.

Reading packets, please wait...
Opening VanSpy.pcap
Read 45243 packets.

1 potential targets

Please specify a dictionary (option -w).
```

### analysis: Part 2 - Retrieving the WiFi Password

Aircrack-NG also makes answering the next question quite simple for us. Provided that our capture file contains a succesful WiFi handshake in it, we can use the same tool to brute-force and extract the WiFi password. We'll need to specify a *wordlist* for this command (i.e. a list of words that the program will attempt to use as passwords). The most popular wordlist to use for such attacks especially CTF challenges is rockyou.txt which includes some of the most commonly used passwords. After jus

**Expected:** $ aircrack-ng VanSpy.pcap -w /usr/share/wordlists/rockyou.txt
...
Aircrack-ng 1.7 

      [00:00:18] 31526/14344392 keys tested (1726.75 k/s) 

      Time left: 2 hours, 18 minutes, 8 seconds                  0.22%

                           KEY FOUND! [ C******** ]

      Master Key     : C4 BB 8C DA 66 C3 72 E6 C2 86 14 84 6E 2B 03 EC 
                       3D 00 2E A7 DE 31 96 BA 86 3A 47 4D 63 3A 48 75 

      Transient Key  : B2 F3 33 91 8A 56 EA 1C 5F BA 8A D7 19 9D A4 62 
                       BA 0A CE C1 46 85 AC 59 4D 38 EA 60 BD D2 88 0B 
                       6A 21 CD 84 B1 A5 07 EA 8F 8B B7 17 B7 DF F4 A2 
                       D8 F3 61 53 32 87 A0 0D 87 78 38 A3 C4 60 E9 B6 

      EAPOL HMAC     : AA CD A8 56 3F 4B AC 08 C8 B1 B8 74 0B 52 2E 6C

### exploitation: Part 3 - Decrypting and Analysing WiFi Traffic

Now that we have a WiFi password we're going to need to decrypt the WiFi traffic in the network capture to be able to continue our investigation further. To do this, in Wireshark go to Edit > Preferences > Protocols > IEEE 802.11 and click on the Edit button next to *Decryption Keys*. Click on the + sign at the bottom left corner and select *Key type* : wpa-pwd and enter the password in the format password:<REDACTED_SECRET> So in our case this will be C:FreeWifiBFC. Then click on OK. We can confirm that thi

Documented artifact:
Windows PowerShell running as user Administrator on INTERN-PC
Copyright (C) Microsoft Corporation. All rights reserved.

PS C:\Users\Administrator> PS C:\Users\Administrator> 
PS C:\Users\Administrator> dir

    Directory: C:\Users\Administrator

Mode                LastWriteTime         Length Name                                             
----                -------------         ------ ----                                             
d-----       11/23/2023   9:47 PM                .ssh                                             
d-r---        3/17/2021   3:13 PM                3D Objects                                       
d-r---        3/17/2021   3:13 PM                Contacts                                         
d-r---       11/25/2023   2:12 PM                Desktop                                          
d-r---        3/17/2021   3:13 PM                Documents                                        
d-r---       11/24/2023

**Expected:** we see some ARP traffic as the ARP table is updated with the attacker's MAC and IP addresses.

### exploitation: Part 4 - Decrypting and Replaying a RDP Session

From the Powershell output we just got to examine, we can see that the attacker retrieved a PFX certificate file and converted the contents *_to_* base64. We can simply copy the cleartext output of this operation and convert it back *from* base64 to recreate the pfx file. An easy way of doing this is to use Cyberchef with the From Base64 Recipe element. Just paste the copied base64 string in the Input box and then click on the *Save* icon on the Output box to save the resulting output to a PFX f

```bash
# git clone https://github.com/GoSecure/pyrdp
```

**Expected:** # sudo apt install python3-pip python3-venv build-essential python3-dev git openssl libgl1-mesa-dev libnotify-bin libxkbcommon-x11-0 libxcb-xinerama0 libxcb-icccm4 libxcb-image0 libxcb-util1 libxcb-keysyms1 libxcb-randr0 libxcb-render-util0 libavformat-dev libavcodec-dev libavdevice-dev libavutil-dev libswscale-dev libswresample-dev libavfilter-dev
...
# sudo reboot 0
...
# pyrdp-convert ../osil7extract.pcap                            
[*] Analyzing PCAP '../osil7extract.pcap' ...
    - {target_ip}:55510 -> {target_ip}:3389 : plaintext
[*] Processing {target_ip}:55510 -> {target_ip}:3389
 42% (3120 of 7405) |##########################################################################                                                                                                      | Elapsed Time: 0:00:01 ETA:   0:00:02
[-] Failed to handle data, continuing anyway: unpack requires a buffer of 4 bytes
 71% (5326 of 7405) |##############################################################################################################################                                                  | Elapsed Time: 0:00:02 ETA:   0:00:01
[-] Failed to handle data, continuing anyway: unpac

### exploitation: Part 4 - Decrypting and Replaying a RDP Session (command 2)

From the Powershell output we just got to examine, we can see that the attacker retrieved a PFX certificate file and converted the contents *_to_* base64. We can simply copy the cleartext output of this operation and convert it back *from* base64 to recreate the pfx file. An easy way of doing this is to use Cyberchef with the From Base64 Recipe element. Just paste the copied base64 string in the Input box and then click on the *Save* icon on the Output box to save the resulting output to a PFX f

```bash
# cd pyrdp
# python3 -m venv venv
# source venv/bin/activate
# pip3 install -U pip setuptools wheel
# pip3 install -U -e '.[full]'
```

**Expected:** # sudo apt install python3-pip python3-venv build-essential python3-dev git openssl libgl1-mesa-dev libnotify-bin libxkbcommon-x11-0 libxcb-xinerama0 libxcb-icccm4 libxcb-image0 libxcb-util1 libxcb-keysyms1 libxcb-randr0 libxcb-render-util0 libavformat-dev libavcodec-dev libavdevice-dev libavutil-dev libswscale-dev libswresample-dev libavfilter-dev
...
# sudo reboot 0
...
# pyrdp-convert ../osil7extract.pcap                            
[*] Analyzing PCAP '../osil7extract.pcap' ...
    - {target_ip}:55510 -> {target_ip}:3389 : plaintext
[*] Processing {target_ip}:55510 -> {target_ip}:3389
 42% (3120 of 7405) |##########################################################################                                                                                                      | Elapsed Time: 0:00:01 ETA:   0:00:02
[-] Failed to handle data, continuing anyway: unpack requires a buffer of 4 bytes
 71% (5326 of 7405) |##############################################################################################################################                                                  | Elapsed Time: 0:00:02 ETA:   0:00:01
[-] Failed to handle data, continuing anyway: unpac

## Source

- Repository: `beta-j/TryHackMe-Rooms`
- Path: `AoC 2023 - SideQuest 1 - The Return of the Yeti.md`
- Commit: `707f177b673d11324a9bc8e60c237284d4c428b1`
- URL: https://github.com/beta-j/TryHackMe-Rooms/blob/707f177b673d11324a9bc8e60c237284d4c428b1/AoC%202023%20-%20SideQuest%201%20-%20The%20Return%20of%20the%20Yeti.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

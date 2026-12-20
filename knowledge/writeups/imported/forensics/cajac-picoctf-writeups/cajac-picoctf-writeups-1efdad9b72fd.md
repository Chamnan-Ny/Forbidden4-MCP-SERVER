# WPA-ing Out

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC854D73B3727A51`
> Repository: Cajac/picoCTF-Writeups
> Original path: Challenge_Library_Exclusive/Forensics/WPA-ing_Out.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Forensics/WPA-ing_Out.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/237

## Concept

Challenge link: https://learn.cylabacademy.org/library/237

## Objective

Reproduce the documented solution for WPA-ing Out and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Find out the name of the network, the SSID
- Crack the password

## Tools

file, wireshark, tshark

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/237

**Expected:** Level: Medium
Points: 200
Tags: Challenge Library Exclusive, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MISTRESSVAMPY

Description:
I thought that my password was super-secret, but it turns out that passwords passed over the AIR can be CRACKED,  
especially if I used the same wireless network password as one in the rockyou.txt credential dump.

Use this 'pcap file' and the rockyou wordlist. The flag should be entered in the <REDACTED_FLAG> format.

Hints:
1. Finding the IEEE 802.11 wireless protocol used in the wireless traffic packet capture is easier with wireshark,  
   the JAWS of the network.
2. Aircrack-ng can make a pcap file catch big air...and crack a password.

### analysis: Find out the name of the network, the SSID

You probably could get away with cracking all the SSIDs in the PCAP file but let's make the cracking more targeted by finding out the SSIDs in the PCAP. We do this for learning in two steps: 1. Finding out the name of the SSID field in Wireshark 2. Listing all the SSID names in tshark (the commandline version of Wireshark) First open the PCAP-file in Wireshark and expand the properties of the first packet. In the status bar at the bottom of the window you can see that the field name for the SSID

```bash
Z:\CTFs\picoCTF\picoGym\Forensics\WPA-ing_Out> tshark -r wpa-ing_out.pcap -T fields -e wlan.ssid | gsort -u | xxd -r -p
Gone_Surfing
```

**Expected:** Z:\CTFs\picoCTF\picoGym\Forensics\WPA-ing_Out>tshark -r wpa-ing_out.pcap -T fields -e wlan.ssid | gsort -u

476f6e655f53757266696e67

### analysis: Crack the password

For cracking I used aircrack-ng together with the rockyou wordlist. The wordlist is included in the Leaked-Databases section of Daniel Miessler's SecLists if you don't have it already. Specify the SSID and the wordlist like this Then password is found very fast and is redacted below.

```bash
Z:\CTFs\picoCTF\picoGym\Forensics\WPA-ing_Out>aircrack-ng -e Gone_Surfing -w C:\Sec-Lists\Passwords\Leaked-Databases\rockyou.txt wpa-ing_out.pcap
```

**Expected:** Aircrack-ng 1.6

      [00:00:04] 1309/14344391 keys tested (292.73 k/s)

      Time left: 13 hours, 38 minutes, 40 seconds                0.01%

                          KEY FOUND! [  ]

      Master Key     : 4B 09 F8 03 77 6A 36 B0 6D 45 9E FC F0 B1 05 69
                       03 DD BC 71 E2 2A CE 4E C4 79 FA AF CB CC C7 F2

      Transient Key  : A3 A3 A3 A3 A3 A3 A3 A3 6A 67 C4 76 95 75 A6 09
                       BF 0E 6E E9 BC 90 73 44 22 CE 81 80 B7 84 0E 0D
                       7D FF B4 7E 0A 9C EE F3 B6 AA BB ED 93 EF 79 25
                       2B A9 21 97 45 C2 27 5D 5E E9 1F 1F D5 07 FB 8E

      EAPOL HMAC     : C5 46 D2 AF 2E 21 BC 3E 0D 3E F4 6E 10 AB BA DA

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Challenge_Library_Exclusive/Forensics/WPA-ing_Out.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Forensics/WPA-ing_Out.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

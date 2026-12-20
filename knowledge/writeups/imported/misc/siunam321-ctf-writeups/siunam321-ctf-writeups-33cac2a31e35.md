# keyboardwarrior

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD7C6C2D6D2ED326`
> Repository: siunam321/CTF-Writeups
> Original path: BuckeyeCTF-2022/Misc/keyboardwarrior/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Misc/keyboardwarrior/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** BuckeyeCTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆ I found a PCAP of some Bluetooth packets being sent on this guy's computer. He's sending some pretty weird stuff, you should take a look. Author: v0rtex Difficulty: Medium

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆ I found a PCAP of some Bluetooth packets being sent on this guy's computer. He's sending some pretty weird stuff, you should take a look. Author: v0rtex Difficulty: Medium

## Objective

Reproduce the documented solution for keyboardwarrior and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

file, wireshark, tshark

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a pcap file, let's open it in WireShark! In WireShark, we can see that there are lots of BlueTooth packets, and the Human Interface Device is interesting to me, as the challenge's description is talking about sending some pretty weird stuff. Let's filter that! After fumbling around, I found that the Human Interface Device packets are something weird, as it only has 1 hex value is different. Now, we can use tshark (Command line version of WireShark)

Documented artifact:
┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/keyboardwarrior]
└─# tshark -r keyboardwarrior.pcap -Y "btatt.value" -T fields -e btatt.value > weird_value.txt

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/keyboardwarrior]
└─# file keyboardwarrior.pcap 
keyboardwarrior.pcap: pcap capture file, microsecond ts (little-endian) - version 2.4 (Bluetooth HCI H4 with pseudo-header, capture length 262144)

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `BuckeyeCTF-2022/Misc/keyboardwarrior/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Misc/keyboardwarrior/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

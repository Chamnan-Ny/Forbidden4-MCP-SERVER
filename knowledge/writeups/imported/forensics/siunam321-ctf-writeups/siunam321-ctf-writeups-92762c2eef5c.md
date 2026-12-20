# Blue Baby Shark

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-179C599F5A95C532`
> Repository: siunam321/CTF-Writeups
> Original path: VU-Cyberthon-2023/Network-Security/Blue-Baby-Shark/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/VU-Cyberthon-2023/Network-Security/Blue-Baby-Shark/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** VU Cyberthon 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Blue Baby Shark and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

file, wireshark

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a packet capture file! Let's open it in WireShark: Let's look at the "Protocol Hierarchy" in "Statistics" tab: In here, we see there are 3 protocols: Dropbox LAN sync Discovery, TCP, ICMP. The Dropbox protocol looks very interesting, as sometimes bad actors will use Dropbox to host their C2 (Command and Control) infrastructure: Hmm... No idea what we can do with that at the moment. In the bottom of the packet capture, I saw that very sussy data. Le

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Network-Security/Blue-Baby-Shark)-[2023.02.25|15:54:42(HKT)]
└> file Blue\ Baby\ Shark.pcapng
Blue Baby Shark.pcapng: pcapng capture file - version 1.0
```

**Expected:** we see there are 3 protocols: Dropbox LAN sync Discovery, TCP, ICMP.

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's a packet capture file! Let's open it in WireShark: Let's look at the "Protocol Hierarchy" in "Statistics" tab: In here, we see there are 3 protocols: Dropbox LAN sync Discovery, TCP, ICMP. The Dropbox protocol looks very interesting, as sometimes bad actors will use Dropbox to host their C2 (Command and Control) infrastructure: Hmm... No idea what we can do with that at the moment. In the bottom of the packet capture, I saw that very sussy data. Le

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Network-Security/Blue-Baby-Shark)-[2023.02.25|15:55:32(HKT)]
└> wireshark Blue\ Baby\ Shark.pcapng
```

**Expected:** we see there are 3 protocols: Dropbox LAN sync Discovery, TCP, ICMP.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `VU-Cyberthon-2023/Network-Security/Blue-Baby-Shark/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/VU-Cyberthon-2023/Network-Security/Blue-Baby-Shark/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

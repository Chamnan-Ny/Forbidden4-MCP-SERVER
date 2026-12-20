# AoC23 Sidequest 1: The Return of the Yeti

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-139A9EF312110E52`
> Repository: Gh05t-1337/CTF-Writeups
> Original path: TryHackMe/AoC23 Sidequest/1 The Return of the Yeti/README.md
> Source: https://github.com/Gh05t-1337/CTF-Writeups/blob/4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3/TryHackMe/AoC23%20Sidequest/1%20The%20Return%20of%20the%20Yeti/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** TryHackMe
**Difficulty:** 

## Description

When looking at the provided pcap using wireshark, we only see CCMP encrypted IEEE 802.11 packets. So, we want to find the wifi name and password to decrypt these, and to answer the first two questions. to get the name, we just take a look at the ssid: For the password, we can use aircrack-ng and the wordlist rockyou.txt. Since aircrack-ng doesn't seem to support pcapng, we first save it as pcap using wireshark. Then we run: Next, we use the wifi name and password we found, to decrypt the packets in wireshark. To do so, go to Edit > Preferences > Protocols > IEEE 802.11 in wireshark, and Edit Decryption keys After clicking on 'OK', you now should be able to see tcp,tls and other packets in w

## Concept

When looking at the provided pcap using wireshark, we only see CCMP encrypted IEEE 802.11 packets. So, we want to find the wifi name and password to decrypt these, and to answer the first two questions. to get the name, we just take a look at the ssid: For the password, we can use aircrack-ng and the wordlist rockyou.txt. Since aircrack-ng doesn't seem to support pcapng, we first save it as pcap using wireshark. Then we run: Next, we use the wifi name and password we found, to decrypt the packets in wireshark. To do so, go to Edit > Preferences > Protocols > IEEE 802.11 in wireshark, and Edit Decryption keys After clicking on 'OK', you now should be able to see tcp,tls and other packets in w

## Objective

Reproduce the documented solution for AoC23 Sidequest 1: The Return of the Yeti and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- IEEE 802.11 Decryption
- TLS Decryption
- Finding the last flags

## Tools

python, file, wireshark

## Phases

### exploitation: IEEE 802.11 Decryption

When looking at the provided pcap using wireshark, we only see CCMP encrypted IEEE 802.11 packets. So, we want to find the wifi name and password to decrypt these, and to answer the first two questions. to get the name, we just take a look at the ssid: For the password, we can use aircrack-ng and the wordlist rockyou.txt. Since aircrack-ng doesn't seem to support pcapng, we first save it as pcap using wireshark. Then we run: Next, we use the wifi name and password we found, to decrypt the packet

```bash
aircrack-ng PACKET_FILE_NAME.pcap -w PATH_TO_ROCKYOU.txt
```

### exploitation: TLS Decryption

When we filter for tcp and scroll all the way down, we see some suspicios traffic that is marked red. Seems as if something was brute-forced. After some more scrolling, the red traffic stops, so the attacker either failed and gave up, or got in. As we see when inspecting the tcp traffic that follows, he got in. When following the tcp stream by right-clicking a packet of it, clicking on Follow and then on TCP Stream, we can see the full thing: The attacker used mimikatz to get the pfx file. He th

```python
# load base64 string from file into variable
with open('base64str','r') as f:
    base64str = f.read()

import base64

# encode base64str as utf-16le, because that's what windows powershell uses
base64_bytes = base64str.encode("utf-16le")

# decode base64 bytes
pfx_bytes = base64.b64decode(base64_bytes)

# write decoded pfx to file
with open('pfx_py.pfx','wb') as f:
	f.write(pfx_bytes)
```

**Expected:** [Convert]::ToBase64String([IO.File]::ReadAllBytes("/users/administrator/LOCAL_MACHINE_Remote Desktop_0_INTERN-PC.pfx"))
...
$b64      = Get-Content "C:\path\to\base64\string\file"
$filename = 'C:\path\to\Rresulting\pfx'

$bytes = [Convert]::FromBase64String($b64)
[IO.File]::WriteAllBytes($filename, $bytes)

### flag_recovery: Finding the last flags

Let's filter for tls, because that's what we just decrypted. We see RDP (Remote Desktop Protocol) Traffic. We also see lot's of nearly identical frames that all have length 200. We can filter them out using frame.len != 200. Also, we are only interessted in the RDP stuff, so let's add rdp to our filter. The resulting filter is: (alternatively, you can also just filter for rdp_cliprdr, because what we're searching for is the clipboard content. But the version i'm using right now doesn't support t

Documented artifact:
tls && frame.len != 200 && rdp

**Expected:** We see RDP (Remote Desktop Protocol) Traffic.

## Source

- Repository: `Gh05t-1337/CTF-Writeups`
- Path: `TryHackMe/AoC23 Sidequest/1 The Return of the Yeti/README.md`
- Commit: `4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3`
- URL: https://github.com/Gh05t-1337/CTF-Writeups/blob/4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3/TryHackMe/AoC23%20Sidequest/1%20The%20Return%20of%20the%20Yeti/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

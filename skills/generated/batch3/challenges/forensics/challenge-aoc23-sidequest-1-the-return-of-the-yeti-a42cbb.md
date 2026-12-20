---
id: challenge-aoc23-sidequest-1-the-return-of-the-yeti-a42cbb
name: AoC23 Sidequest 1: The Return of the Yeti
description: When looking at the provided pcap using wireshark, we only see CCMP encrypted IEEE 802.11 packets. So, we want to find the wifi name and password to decrypt these, and to answer the first two questions. to get the name, we just take a look at the ssid: For the password, we can use aircrack-ng and the wordlist rockyou.txt. Since aircrack-ng doesn't seem to support pcapng, we first save it as pcap using wireshark. Then we run: Next, we use the wifi name and password we found, to decrypt the packets in wireshark. To do so, go to Edit > Preferences > Protocols > IEEE 802.11 in wireshark, and Edit 
category: forensics
triggers: [aoc23 sidequest 1 the return of the yeti, memory_forensics, tryhackme, aoc23, sidequest, return, yeti]
tools: [python, file, wireshark]
artifacts: [.txt, .pcap]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: gh05t-1337-ctf-writeups-6ddffa635303
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# AoC23 Sidequest 1: The Return of the Yeti

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `gh05t-1337-ctf-writeups-6ddffa635303.json` (`TECH-139A9EF312110E52`)
**Source validation:** `imported`

## When to use

- AoC23 Sidequest 1: The Return of the Yeti
- memory_forensics
- TryHackMe

## Steps

### 1. IEEE 802.11 Decryption

When looking at the provided pcap using wireshark, we only see CCMP encrypted IEEE 802.11 packets. So, we want to find the wifi name and password to decrypt these, and to answer the first two questions. to get the name, we just take a look at the ssid: For the password, we can use aircrack-ng and the wordlist rockyou.txt. Since aircrack-ng doesn't seem to support pcapng, we first save it as pcap using wireshark. Then we run: Next, we use the wifi name and password we found, to decrypt the packet

```bash
aircrack-ng PACKET_FILE_NAME.pcap -w PATH_TO_ROCKYOU.txt
```

### 2. TLS Decryption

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

**Expected:** [Convert]::ToBase64String([IO.File]::ReadAllBytes("/users/administrator/LOCAL_MACHINE_Remote Desktop_0_INTERN-PC.pfx")) ... $b64 = Get-Content "C:\path\to\base64\string\file" $filename = 'C:\path\to\Rresulting\pfx' $bytes = [Convert]::FromBase64String($b64) [IO.File]::WriteAllBytes($filename, $bytes)

### 3. Finding the last flags

Let's filter for tls, because that's what we just decrypted. We see RDP (Remote Desktop Protocol) Traffic. We also see lot's of nearly identical frames that all have length 200. We can filter them out using frame.len != 200. Also, we are only interessted in the RDP stuff, so let's add rdp to our filter. The resulting filter is: (alternatively, you can also just filter for rdp_cliprdr, because what we're searching for is the clipboard content. But the version i'm using right now doesn't support t Documented artifact: tls && frame.len != 200 && rdp

**Expected:** We see RDP (Remote Desktop Protocol) Traffic.

## Placeholders to review

`PACKET_FILE_NAME`, `PATH_TO_ROCKYOU`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

---
id: challenge-henpeck-b39184
name: Henpeck
description: We have a .pcap file, which always screams wireshark to me! So here we go: This is a usb capture analysis.... I don't really have experience with those, so Google was my friend.
category: forensics
triggers: [henpeck, network_forensics, unknown]
tools: [python, file, wireshark]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-nahamcon-2021-writeups-85a475ecbb3e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Henpeck

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-nahamcon-2021-writeups-85a475ecbb3e.json` (`TECH-9EE123F3371BA044`)
**Source validation:** `imported`

## When to use

- Henpeck
- network_forensics
- Unknown

## Steps

### 1. Research

After googling wireshark usb capture for ctf I got this link. It's a really good read, and has everything you need to solve this. Use the following filter: One thing you will need to do is format the python code correctly, like this: Documented artifact: ((usb.transfer_type == 0x01) && (frame.len == 72)) && !(usb.capdata == 00:00:00:00:00:00:00:00)

### 2. Research (command 2)

After googling wireshark usb capture for ctf I got this link. It's a really good read, and has everything you need to solve this. Use the following filter: One thing you will need to do is format the python code correctly, like this:

```python
newmap = {
2: "PostFail",
4: "a",
5: "b",
6: "c",
7: "d",
8: "e",
9: "f",
10: "g",
11: "h",
12: "i",
13: "j",
14: "k",
15: "l",
16: "m",
17: "n",
18: "o",
19: "p",
20: "q",
21: "r",
22: "s",
23: "t",
24: "u",
25: "v",
26: "w",
27: "x",
28: "y",
29: "z",
30: "1",
31: "2",
32: "3",
33: "4",
34: "5",
35: "6",
36: "7",
37: "8",
38: "9",
39: "0",
40: "Enter",
41: "esc",
42: "del",
43: "tab",
44: "space",
45: "-",
47: "[",
48: "]",
56: "/",
57: "CapsLock",
79: "RightArrow",
80: "LetfArrow"
}

myKeys = open('hex.txt')
i = 1
for line in myKeys:
	bytesArray = bytearray.fromhex(line.strip())
	#print "Line Number: " + str(i)
	for byte in bytesArray:
		if byte != 0:
			keyVal = int(byte)
			if keyVal in newmap:
				print newmap[keyVal]
			else:
				print "No map found for this value " + str(keyVal)
	i+=1
```

### 3. Research (command 3)

After googling wireshark usb capture for ctf I got this link. It's a really good read, and has everything you need to solve this. Use the following filter: One thing you will need to do is format the python code correctly, like this: Documented artifact: <REDACTED_FLAG>

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

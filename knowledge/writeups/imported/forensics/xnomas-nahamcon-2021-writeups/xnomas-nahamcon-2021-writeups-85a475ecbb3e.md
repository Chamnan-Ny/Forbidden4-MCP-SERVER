# Henpeck

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9EE123F3371BA044`
> Repository: xnomas/Nahamcon-2021-Writeups
> Original path: henpeck/README.md
> Source: https://github.com/xnomas/Nahamcon-2021-Writeups/blob/b043e15b29b0613b1f5748449a934c4a180fcdf8/henpeck/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

We have a .pcap file, which always screams wireshark to me! So here we go: This is a usb capture analysis.... I don't really have experience with those, so Google was my friend.

## Concept

We have a .pcap file, which always screams wireshark to me! So here we go: This is a usb capture analysis.... I don't really have experience with those, so Google was my friend.

## Objective

Reproduce the documented solution for Henpeck and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Research
- Research (command 2)
- Research (command 3)

## Tools

python, file, wireshark

## Phases

### analysis: Research

After googling wireshark usb capture for ctf I got this link. It's a really good read, and has everything you need to solve this. Use the following filter: One thing you will need to do is format the python code correctly, like this:

Documented artifact:
((usb.transfer_type == 0x01) && (frame.len == 72)) && !(usb.capdata == 00:00:00:00:00:00:00:00)

### analysis: Research (command 2)

After googling wireshark usb capture for ctf I got this link. It's a really good read, and has everything you need to solve this. Use the following filter: One thing you will need to do is format the python code correctly, like this:

```py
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

### analysis: Research (command 3)

After googling wireshark usb capture for ctf I got this link. It's a really good read, and has everything you need to solve this. Use the following filter: One thing you will need to do is format the python code correctly, like this:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `xnomas/Nahamcon-2021-Writeups`
- Path: `henpeck/README.md`
- Commit: `b043e15b29b0613b1f5748449a934c4a180fcdf8`
- URL: https://github.com/xnomas/Nahamcon-2021-Writeups/blob/b043e15b29b0613b1f5748449a934c4a180fcdf8/henpeck/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

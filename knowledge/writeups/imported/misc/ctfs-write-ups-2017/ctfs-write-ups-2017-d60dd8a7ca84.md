# Ph0wn CTF: Smart B33r - Stage 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B45339D5CABF7B81`
> Repository: ctfs/write-ups-2017
> Original path: ph0wn-ctf-2017/system/smartb33r-stage1-100/README.md
> Source: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/ph0wn-ctf-2017/system/smartb33r-stage1-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Ph 0 Wn CTF 2017
**Difficulty:** 

## Description

This morning, our management came up with a great idea. Yes, for once, it was really a great idea: a smart draught beer-tapping machine! We decided to implement it right away, and you'll be working on our Arduino prototype. Come and get one, and see if you get closer to b33r. Nota. Oops, we forgot to set up the wifi. Update: To solve this challenge, you need to find a way to extract the device's firmware! Rules: Book a time slot to get the Arduino prototype Please do not physically destroy our prototype. Author: Tony Beer

## Concept

This morning, our management came up with a great idea. Yes, for once, it was really a great idea: a smart draught beer-tapping machine! We decided to implement it right away, and you'll be working on our Arduino prototype. Come and get one, and see if you get closer to b33r. Nota. Oops, we forgot to set up the wifi. Update: To solve this challenge, you need to find a way to extract the device's firmware! Rules: Book a time slot to get the Arduino prototype Please do not physically destroy our prototype. Author: Tony Beer

## Objective

Reproduce the documented solution for Ph0wn CTF: Smart B33r - Stage 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Dumping in raw (easier)
- Dumping in raw (easier) (command 2)
- Dumping in Intel Hex mode (longer)
- Dumping in Intel Hex mode (longer) (command 2)

## Tools

python, strings, file

## Phases

### exfiltration: Dumping in raw (easier)

You might need to sudo. Then, do: So, the first flag is <REDACTED_FLAG>

```bash
cd ~/softs/arduino-1.8.5/hardware/tools/avr/bin
./avrdude -p m328p -P /dev/ttyACM0 -c arduino -C ../etc/avrdude.conf -U flash:
r:flash.raw:r
...
avrdude: writing output file "challenge.raw"

avrdude: safemode: hfuse reads as 0
avrdude: safemode: efuse reads as 0
avrdude: safemode: Fuses OK (E:00, H:00, L:00)

avrdude done.  Thank you.
```

### exfiltration: Dumping in raw (easier) (command 2)

You might need to sudo. Then, do: So, the first flag is <REDACTED_FLAG>

```bash
<REDACTED_FLAG>
```

### exfiltration: Dumping in Intel Hex mode (longer)

Then, you need to convert the file to binary format. For that, there is an Intel hex python package: sudo pip install bincopy. Then, convert with this small script:

```bash
cd ~/softs/arduino-1.8.5/hardware/tools/avr/bin
./avrdude -p m328p -P /dev/ttyACM0 -v -c arduino -C ../etc/avrdude.conf -U fla
sh:r:challenge.ihex:i

avrdude: Version 6.2
...
avrdude: writing output file "challenge.ihex"

avrdude: safemode: hfuse reads as 0
avrdude: safemode: efuse reads as 0
avrdude: safemode: Fuses OK (E:00, H:00, L:00)

avrdude done.  Thank you.
```

### exfiltration: Dumping in Intel Hex mode (longer) (command 2)

Then, you need to convert the file to binary format. For that, there is an Intel hex python package: sudo pip install bincopy. Then, convert with this small script:

```python
import bincopy
import sys

f = bincopy.BinFile()
f.add_ihex_file(sys.argv[1])
print(f.as_binary())
```

### analysis: Using Hydrabus (Balda)

Connecting to the device, we are greeted with this message : A hint on the challenge description tells us that we need to dump the firmware to get the flag. Let's go. I took my Hydrabus and connected its SPI2 interface on the ICSP connector of the arduino board. Once connected, we just need to run the following command to dump the firmware : Once completed, running strings /tmp/flash shows the first flag : this was to simply dump the firmware using DFU, so no extra hardware was needed.

```bash
<REDACTED_FLAG>
```

**Expected:** Ph0wn Arduino challenge v1.3

Attempting to connect to WPA2 wifi with stage1 pass...
Stage 2: find the other flag!
[-] Attempting to connect with stage2 pass...
[-] Not connected to wifi
...
avrdude -v -v -v -p m328p -c buspirate -P /dev/hydrabus -U flash:r:/tmp/flash:r

## Source

- Repository: `ctfs/write-ups-2017`
- Path: `ph0wn-ctf-2017/system/smartb33r-stage1-100/README.md`
- Commit: `29056b28ac3afdc026f36f00a597652149ef3225`
- URL: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/ph0wn-ctf-2017/system/smartb33r-stage1-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

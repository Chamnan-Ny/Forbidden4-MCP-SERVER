# m00nwalk

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E12C80FB9617D58`
> Repository: Dvd848/CTFs
> Original path: 2019_picoCTF/m00nwalk.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/m00nwalk.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Decode this message from the moon. A WAV file was attached. Hints: How did pictures from the moon landing get sent back to Earth? What is the CMU mascot?, that might help select a RX option

## Concept

Decode this message from the moon. A WAV file was attached. Hints: How did pictures from the moon landing get sent back to Earth? What is the CMU mascot?, that might help select a RX option

## Objective

Reproduce the documented solution for m00nwalk and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)

## Tools

file

## Phases

### exploitation: Solution:

Nothing meaningful can be identified listening to the file. Also visualizing the file didn't lead anywhere. The hint suggests that this is related to how images from the moon landing were transmitted back to earth. Some research leads to SSTV: Slow Scan television (SSTV) is a picture transmission method used mainly by amateur radio operators, to transmit and receive static pictures via radio in monochrome or color. The Apollo TV cameras used SSTV to transmit images from inside Apollo 7, Apollo 8

```bash
root@kali:/media/sf_CTFs/pico/m00nwalk# apt-get install qsstv
root@kali:~# pactl load-module module-null-sink sink_name=virtual-cable
22
root@kali:~# pavucontrol # A GUI will pop-up, go to the "Output Devices" tab to verify that you have the "Null Output" device
root@kali:~# qsstv # The program GUI will pop-up, go to "Options" -> "Configuration" -> "Sound" and select the "PulseAudio" Audio Interface
root@kali:~# # Back in the pavucontrol GUI, select the "Recording" tab and specify that QSSTV should capture audio from the Null Output
```

**Expected:** root@kali:/media/sf_CTFs/pico/m00nwalk# paplay -d virtual-cable message.wav

### exploitation: Solution: (command 2)

Nothing meaningful can be identified listening to the file. Also visualizing the file didn't lead anywhere. The hint suggests that this is related to how images from the moon landing were transmitted back to earth. Some research leads to SSTV: Slow Scan television (SSTV) is a picture transmission method used mainly by amateur radio operators, to transmit and receive static pictures via radio in monochrome or color. The Apollo TV cameras used SSTV to transmit images from inside Apollo 7, Apollo 8

```bash
root@kali:/media/sf_CTFs/pico# pactl list short modules | grep null
22      module-null-sink        sink_name=virtual-cable
root@kali:/media/sf_CTFs/pico# pactl unload-module 22
```

**Expected:** root@kali:/media/sf_CTFs/pico/m00nwalk# paplay -d virtual-cable message.wav

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_picoCTF/m00nwalk.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/m00nwalk.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

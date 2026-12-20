# R2-Dbag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A39889CADD8DC7C0`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/blazectf-2018/r2-dbag-420/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/blazectf-2018/r2-dbag-420/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for R2-Dbag.

## Concept

Reproduce the documented solution for R2-Dbag and recover the flag.

## Objective

Reproduce the documented solution for R2-Dbag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

netcat, python, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
R2-Dbag is listening to what you're telling him and is willing to do what you're asking.

Note: this challenge is the follow up of GongFou, which should be solved first.

Note 2: This challenge was tested on Ubuntu 16.04 and works fine. It seems there are problems with some versions of nc though. Try option -q 1 (which fixes the problem in Debian or Kali, that use /bin/nc.traditional).

nc r2dbag.420blaze.in 420

Author: DuSu
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
ls
R2-Dbag.py
bin
boot
dev
etc
home
lib
lib64
lib_sound_R2_Dbag.py

media
mnt
opt
proc
root
run
sbin
srv
sys
tmp
usr
var

cat lib_sound_R2_Dbag.py
#!/usr/bin/env python

import math
import wave
import array
fromm numpy import fft

# global settings
NCHAN = 1 # mono
NBITS = 16 # 16-bit ADC
NBYTES = NBITS / 8
MAXV = 2 ** (NBITS - 1) - 1 # maximum value
FP = 2 ** 5 # "pulse" (coding byte) duration is 1 / FP
FS = 2 ** 15 # sampling frequency
N = FS // FP # number of samples per "pulse"
BASE = 128 # base frequency in units of FP
FB = BASE * FP # base frequency
GAP = 8 # gap between two frequencies in units of FP
FG = GAP * FP # gap between two frequencies

def hann(i):
    return (1.0 - math.cos(2 * math.pi * i / (N - 1))) / 2.0

def cosine(i, f):
    return math.cos(2 * math.pi * f * i / FS)

def byte_to_cosines(byte, i):
    res = cosine(i, FB)
    nb = 1
    b = 1
    while byte:
        if byte & 1:
            res += cosine(i, FB + b * FG)
            nb += 1
        b += 1
        byte >>= 1
    res *= MAXV / nb
    return res

def byte_to_pulse(byte):
    pulse = array.array('h')
    for i in range(N):
        pulse.append(int(byte_to_cosines(byte, i)
            * hann(i)))
    return pulse

def string_to_pulses(string):
    pulses = array.array('h')
    for c in string:
        pulses.extend(byte_to_pulse(ord(c)))
    return pulses

def pulse_to_byte(pulse):
    ft = map(abs, fft.rfft(pulse))
    s = sum(ft)
    ft /= s
    m = max(ft)
    if ft[BASE]  m / 2:
            res += 1
    return res

def write_string_to_wave(string, filename):
    try:
        f = wave.open(filename, 'w')
    except wave.Error:
        print('ENOWAV')
        exit(0)
    pulses = string_to_pulses(string)
    assert len(string) * N == len(pulses)
    f.setparams((NCHAN, NBYTES, FS, len(string) * N, 'NONE', 'Uncompressed'))
    f.writeframes(pulses.tostring())
    f.close()

def read_wave_to_string(filename):
    try:
        f = wave.open(filename, 'r')
    except:
        print('ENOWAV')
        exit(0)
    (nchannels, sampwidth, framerate, nframes, comptype, compname) = f.getparams()
    pulses = array.array('h', f.readframes(nframes))
    f.close()

    string = ''
    for i in range(len(pulses) // N):
        pulse  = pulses[N * i : N * (i + 1)]
        byte = pulse_to_byte(pulse)
        string += chr(byte)
    return string

cat R2-Dbag.py
#!/usr/bin/env python

from lib_sound_R2_Dbag import *
import suubprocess
import sys
import StringIO

MAX_LEN = 64

rcv = StringIO.StringIO(sys.stdin.read())
dec = read_wave_to_string(rcv)
if len(dec) < 6:
    print("Message too short")
    exit(0)
if dec[0] != '\xff':
    print('First byte must be \\xff')
    exit(0)
if dec[-1] != '\xff':
    print('Last byte must be \\xff')
    exit(0)
action = dec[1:5]
if action != 'EXEC':
    print('Action "%s" is not implemented, use EX
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/blazectf-2018/r2-dbag-420/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/blazectf-2018/r2-dbag-420/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

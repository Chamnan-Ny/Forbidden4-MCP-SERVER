# HITB-XCTF GSEC CTF 2018 Quals

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-145C701017168E0B`
> Repository: balsn/ctf_writeup
> Original path: 20180411-hitbxctfqual/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20180411-hitbxctfqual/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 20180411 Hitbxctfqual
**Difficulty:** 

## Description

In this challenge give us two file. A pcap file and a chm file. The chm file is useless. The pcap file has a large size, because it is downloading windows update file. After some digging, I found the dns query is interesting. we can extract some base64 string. And I found a script after base64 decoding. $GET_FILE = 'get-fle' $DOWN_EXEC = 'dow-exe' $RUN_CMD = 'run-cmd' $GET_REG = 'get-reg' $GET_TASK = 'get-tak' $GET_UPDATE = 'get-upd' $GET_REP = 'get-rep' $STATUS_INIT = 0x0000 $STATUS_REGED = 0x8000 $STATUS_TASK = $STATUS_REGED -bor 0x1 $STATUS_PADD = $STATUS_REGED -bor 0x2 $url = 'http://{target_ip}/cc/cc.php' $status = $STATUS_INIT $task = $null $running = $True $pubk = (1501,377753) fun

## Concept

In this challenge give us two file. A pcap file and a chm file. The chm file is useless. The pcap file has a large size, because it is downloading windows update file. After some digging, I found the dns query is interesting. we can extract some base64 string. And I found a script after base64 decoding. $GET_FILE = 'get-fle' $DOWN_EXEC = 'dow-exe' $RUN_CMD = 'run-cmd' $GET_REG = 'get-reg' $GET_TASK = 'get-tak' $GET_UPDATE = 'get-upd' $GET_REP = 'get-rep' $STATUS_INIT = 0x0000 $STATUS_REGED = 0x8000 $STATUS_TASK = $STATUS_REGED -bor 0x1 $STATUS_PADD = $STATUS_REGED -bor 0x2 $url = 'http://{target_ip}/cc/cc.php' $status = $STATUS_INIT $task = $null $running = $True $pubk = (1501,377753) fun

## Objective

Reproduce the documented solution for HITB-XCTF GSEC CTF 2018 Quals and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- hacku (sces60107)
- hacku (sces60107) (command 2)
- hacku (sces60107) (command 3)
- easy\_pub (sasdf)

## Tools

nmap, curl, python, pwntools, gdb, file, zsteg, wireshark, radare2, dig, pngcheck

## Phases

### analysis: hacku (sces60107)

In this challenge give us two file. A pcap file and a chm file. The chm file is useless. The pcap file has a large size, because it is downloading windows update file. After some digging, I found the dns query is interesting. we can extract some base64 string. And I found a script after base64 decoding. $GET_FILE = 'get-fle' $DOWN_EXEC = 'dow-exe' $RUN_CMD = 'run-cmd' $GET_REG = 'get-reg' $GET_TASK = 'get-tak' $GET_UPDATE = 'get-upd' $GET_REP = 'get-rep' $STATUS_INIT = 0x0000 $STATUS_REGED = 0x8

Documented artifact:
They use `rsa` to encrypt message. the n is easy to factor.

Still, we can find out the encrypted message from pcap file.

We also extract two things from those message. The first one is a rar file, the second is a ps1 script.

We cannot open the rar file. After a few hour, the host change the challenge. Now we have flag part1 instead of rar file. The flag part1 is `<REDACTED_FLAG>

Let's see the ps1 script. It actually generate a exe file at the temp directory.

Then, we can reverse that exe file.

I found out that it's trying to write something on MBR. 

The final step is reversing what it write on MBR. It's 80286 architecture.

Now we just need decode the encryted flag part2.

**Expected:** I dumped all `XX` bytes in previous pattern but didn't figure out how to decode it. So I decided to dig into these functions. It tooks me about half hour to manually decompile `fcn.ffa` to following (wrong) psuedo code:
...
Ahh, `fcn.ffa` is `Keyboard::_press`!! It turns out that `fcn.f62` is `Keyboard::_release` and `fcn.bda`, which use timer register `TCNT0`, is `delay`.

Take our previous dump of parameters, convert it to keystroke, and the flag shows up.
...
When you try to fix the crc checksum, you will notice that  the size of IDAT chunk is also wrong. The true size is 1164470 not 1162839

After corrected all faults, just use `zsteg` to detect any interesting things and also extract them.
...
Now we have a 7z file, but we need password.
The 7z file is actually appended with the password.

### analysis: hacku (sces60107) (command 2)

In this challenge give us two file. A pcap file and a chm file. The chm file is useless. The pcap file has a large size, because it is downloading windows update file. After some digging, I found the dns query is interesting. we can extract some base64 string. And I found a script after base64 decoding. $GET_FILE = 'get-fle' $DOWN_EXEC = 'dow-exe' $RUN_CMD = 'run-cmd' $GET_REG = 'get-reg' $GET_TASK = 'get-tak' $GET_UPDATE = 'get-upd' $GET_REP = 'get-rep' $STATUS_INIT = 0x0000 $STATUS_REGED = 0x8

Documented artifact:
### sdsun (sces60107 sasdf)

The first thing you will notice is that the binary is packed by upx.

The way I unpack the binary is using gdb. I let the binary exectue for a while. It will be unpacked in the memory. So I can dump the whole memory in gdb.

Now I have the unpacked binary. but it is hard to understand it.

I found some feature indicating that this binary is written in Go language.

Then I use this [script](https://gitlab.com/zaytsevgu/goutils/blob/master/go_renamer.py) to recover the symbol. It will be much easier to understand this binary.

It seems like there is a backdoor. This binary will listen to a random port. And it will output the port number.

The communication with the backdoor is compressed. and it use zlib. Also, the communication format is json.

The backdoor will give you flag if your command is `{"action":"GetFlag"}`. We found this rule in `main.Process`

Now we have the flag `<REDACTED_FLAG>`

### hex (sasdf)
A arduino challenge, data

**Expected:** I dumped all `XX` bytes in previous pattern but didn't figure out how to decode it. So I decided to dig into these functions. It tooks me about half hour to manually decompile `fcn.ffa` to following (wrong) psuedo code:
...
Ahh, `fcn.ffa` is `Keyboard::_press`!! It turns out that `fcn.f62` is `Keyboard::_release` and `fcn.bda`, which use timer register `TCNT0`, is `delay`.

Take our previous dump of parameters, convert it to keystroke, and the flag shows up.
...
When you try to fix the crc checksum, you will notice that  the size of IDAT chunk is also wrong. The true size is 1164470 not 1162839

After corrected all faults, just use `zsteg` to detect any interesting things and also extract them.
...
Now we have a 7z file, but we need password.
The 7z file is actually appended with the password.

### analysis: hacku (sces60107) (command 3)

In this challenge give us two file. A pcap file and a chm file. The chm file is useless. The pcap file has a large size, because it is downloading windows update file. After some digging, I found the dns query is interesting. we can extract some base64 string. And I found a script after base64 decoding. $GET_FILE = 'get-fle' $DOWN_EXEC = 'dow-exe' $RUN_CMD = 'run-cmd' $GET_REG = 'get-reg' $GET_TASK = 'get-tak' $GET_UPDATE = 'get-upd' $GET_REP = 'get-rep' $STATUS_INIT = 0x0000 $STATUS_REGED = 0x8

Documented artifact:
I gave up.

#### Second try
After the third hint `Keyboard` is out, I suddenly realized that MCU of Arduino Micro is ATmega32u4, a USB enabled device, rather than common arduino MCU ATmega328p. Everything makes sense now. The structure in 0x77 must be USB keyboard report which has 6 slot (a obvious sign if you are familar with NKRO or know the difference between PS2 and USB keyboard). Here's source code from Arduino's Keyboard library:

**Expected:** I dumped all `XX` bytes in previous pattern but didn't figure out how to decode it. So I decided to dig into these functions. It tooks me about half hour to manually decompile `fcn.ffa` to following (wrong) psuedo code:
...
Ahh, `fcn.ffa` is `Keyboard::_press`!! It turns out that `fcn.f62` is `Keyboard::_release` and `fcn.bda`, which use timer register `TCNT0`, is `delay`.

Take our previous dump of parameters, convert it to keystroke, and the flag shows up.
...
When you try to fix the crc checksum, you will notice that  the size of IDAT chunk is also wrong. The true size is 1164470 not 1162839

After corrected all faults, just use `zsteg` to detect any interesting things and also extract them.
...
Now we have a 7z file, but we need password.
The 7z file is actually appended with the password.

### analysis: easy\_pub (sasdf)

Perform the documented easy\_pub (sasdf) step.

```python
bytes_to_long(b'\x00\xff') == bytes_to_long(b'\xff') == 255
long_to_bytes(bytes_to_long(b'\x00\xff')) == b'\xff'
```

### analysis: streamgamex (sasdf)

Use first 24 bits of output as state. Run in reverse direction to get lower 24 bits of initial state (i.e. flag). Bruteforce first 17 bits that satisfy sha256 given in hint.

```python
mask = 0b10110110110011010111001101011010101011011
for _ in range(24):
    lastbit = state & 1
    state >>= 1
    i = (state & mask)
    while i!=0:
        lastbit^=(i&1)
        i=i>>1
    state|=(lastbit<<23)
    print('State: %s' % bin(state)[2:].rjust(24, '0'))
state = bin(state)[2:].rjust(24, '0')
```

**Expected:** output as state.

### analysis: base (how2hack)

This challenge let user input one string and output the "encoded" string. Our goal is to decode the given string, which is the flag: 2SiG5c9KCepoPA3iCyLHPRJ25uuo4AvD2/7yPHj2ReCofS9s47LU39JDRSU= From the challenge name, I quickly think of base64 and other similar encoding algorithm. However I can't really tell how it works as it encodes the string totally different as the usual one. I try to spam some string and see what I can get, and I think Brute Forcing may help. Note: I try to scan through a

```python
flag = '2SiG5c9KCepoPA3iCyLHPRJ25uuo4AvD2/7yPHj2ReCofS9s47LU39JDRSU='
possibilities = range(0x30, 0x3a)          # 0-9
possibilities.extend(range(0x61, 0x67))    # a-f
choose = ''
while True:
    print flag
    for i in possibilities:
        r.sendline(choose+chr(i))
        print r.recvline().strip()
    choose = raw_input().strip()
```

**Expected:** output the "encoded" string.

### analysis: base (how2hack) (command 2)

This challenge let user input one string and output the "encoded" string. Our goal is to decode the given string, which is the flag: 2SiG5c9KCepoPA3iCyLHPRJ25uuo4AvD2/7yPHj2ReCofS9s47LU39JDRSU= From the challenge name, I quickly think of base64 and other similar encoding algorithm. However I can't really tell how it works as it encodes the string totally different as the usual one. I try to spam some string and see what I can get, and I think Brute Forcing may help. Note: I try to scan through a

Documented artifact:
>>> '5869616f6d6f40466c61707079506967'.decode('hex')
'Xiaomo@FlappyPig'

**Expected:** output the "encoded" string.

### analysis: kivy simple (sces60107)

First I extract the classes.dex and try analyse the code. Eventually I found that this apk is using python. The python script is hidden in the private.mp3 Though the scripts is compiled, you can use uncompyle2. Now we have the main.py from kivy.uix.popup import Popup from kivy.app import App from kivy.uix.label import Label from kivy.uix.textinput import TextInput from kivy.uix.button import Button from kivy.uix.boxlayout import BoxLayout import binascii import marshal import zlib class LoginScr

**Expected:** There is a second stage. But it is not difficult to understand.

The following is the script to extract flag

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20180411-hitbxctfqual/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20180411-hitbxctfqual/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

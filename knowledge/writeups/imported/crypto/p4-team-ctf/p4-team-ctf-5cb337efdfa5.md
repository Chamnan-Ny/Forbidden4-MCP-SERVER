# EX5 (re, 26 solved, 500p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55C152955F7E128C`
> Repository: p4-team/ctf
> Original path: 2018-07-13-meepwn-ctf/re_EX5/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-13-meepwn-ctf/re_EX5/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2018 07 13 Meepwn CTF
**Difficulty:** 

## Description

The task is to reverse-engineer strange file that isn't recognizable by file program: But we can see that the first 3 bytes are EX5. I googled this magic and I've found that this extension is supported by program MetaTrader5. EX5 is a compiled script written in MQL5 language which is a language for automated strategies. I installed MetaTrader5 and I've run this script (dragged and dropped the file).

## Concept

The task is to reverse-engineer strange file that isn't recognizable by file program: But we can see that the first 3 bytes are EX5. I googled this magic and I've found that this extension is supported by program MetaTrader5. EX5 is a compiled script written in MQL5 language which is a language for automated strategies. I installed MetaTrader5 and I've run this script (dragged and dropped the file).

## Objective

Reproduce the documented solution for EX5 (re, 26 solved, 500p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Breaking the flag
- Breaking the flag (command 2)
- Breaking the flag (command 3)

## Tools

strings, file

## Phases

### recon: Reconnaissance

The task is to reverse-engineer strange file that isn't recognizable by file program: But we can see that the first 3 bytes are EX5. I googled this magic and I've found that this extension is supported by program MetaTrader5. EX5 is a compiled script written in MQL5 language which is a language for automated strategies. I installed MetaTrader5 and I've run this script (dragged and dropped the file).

**Expected:** a@x:~/Desktop/ex5$ file M.ex5 
M.ex5: data
...
MetaTrader 5 is a free application for traders allowing to perform technical analysis and trading operations in the Forex and exchange markets.

### flag_recovery: Breaking the flag

I've loaded the compiled script by clicking 2 times on it (placed on Desktop). Then, I've run this script in MetaTrader5 (Clicked on it). Then I launched process hacker. There was a process called terminal64.exe. I've filtered the memory for string "flag". I did this in the following way: I've clicked on the process and went to tab "memory". Button "strings" -> check mapped, image, private -> ok -> filter -> contains -> "flag". One of these was very promising - 0x2d50b56: your flag: %s. I follow

Documented artifact:
MdgsskESNr]8`am?}"M!KA~$G[v/\x7fvAO\x14S\x16G\x17X

### flag_recovery: Breaking the flag (command 2)

I've loaded the compiled script by clicking 2 times on it (placed on Desktop). Then, I've run this script in MetaTrader5 (Clicked on it). Then I launched process hacker. There was a process called terminal64.exe. I've filtered the memory for string "flag". I did this in the following way: I've clicked on the process and went to tab "memory". Button "strings" -> check mapped, image, private -> ok -> filter -> contains -> "flag". One of these was very promising - 0x2d50b56: your flag: %s. I follow

Documented artifact:
>>> xor('MdgsskESN','MeePwnCTF')
'\x00\x01\x02#\x04\x05\x06\x07\x08'

### flag_recovery: Breaking the flag (command 3)

I've loaded the compiled script by clicking 2 times on it (placed on Desktop). Then, I've run this script in MetaTrader5 (Clicked on it). Then I launched process hacker. There was a process called terminal64.exe. I've filtered the memory for string "flag". I did this in the following way: I've clicked on the process and went to tab "memory". Button "strings" -> check mapped, image, private -> ok -> filter -> contains -> "flag". One of these was very promising - 0x2d50b56: your flag: %s. I follow

Documented artifact:
>>> xor('MdgsskESNr]8`am?}"M!KA~$G[v/\x7fvAO\x14S\x16G\x17X',range(0,50))
'<REDACTED_FLAG>kCOZY@i~`]m\t'
>>>

## Source

- Repository: `p4-team/ctf`
- Path: `2018-07-13-meepwn-ctf/re_EX5/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-13-meepwn-ctf/re_EX5/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

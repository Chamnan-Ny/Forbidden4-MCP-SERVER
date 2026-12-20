# CRC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD1120AA38958BEF`
> Repository: p4-team/ctf
> Original path: 2016-06-04-backdoor-ctf/crypto_crc/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-06-04-backdoor-ctf/crypto_crc/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 06 04 Backdoor CTF
**Difficulty:** 

## Description

Public 2016 06 04 backdoor ctf write-up for CRC.

## Concept

Public 2016 06 04 backdoor ctf write-up for CRC.

## Objective

Reproduce the documented solution for CRC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** [adam@adam-Y510P ~/CTF/backdoor/zipcrc]λ unzip -lv 0.zip
Archive:  0.zip
 Length   Method    Size  Cmpr    Date    Time   CRC-32   Name
--------  ------  ------- ---- ---------- ----- --------  ----
       5  Stored        5   0% 2015-11-26 19:49 a36bb2ae  0.txt
--------          -------  ---                            -------
       5                5   0%                            1 file

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** [ p,id] [ func] [h&3o4] [func(] [) { e] [.ERM*] [H'9!R] [!LZW(] ["; fo] [ngxh4]
[t|g{] [r($i ] 
[PL]l4]                         [ESV$!] [^y#Hz]         [Qp+Rx]
                                        [cho "]         [lag: ]                
                                        ['3!6]          [p.;;4]                 

[!ol:4] [$i @h] [Yj!Ig] [qJIHu]
                        [i++) ]         [chr(0] [d{m!?]        
                        [udw(4]         ['.)$]  [x41 +]          

[ ^ 0x] [-}u!1] [ 0x19] [)); e] [.ERM*] [,RS>p] [ao:tz] [2JHW<] [*4DeR]
[PbQ5(] [12) %] [<$0-]  [5fg!q] [B6In]  [@!~:4] [} fun] [Bv9Rl]
[q<A\d] [`PHL9] [LCU5}] [xKZLy] [^y#Hz] [\n"; ]         [^9eSx] 
                                [cho "] [anSx]          [c(); ]         
                                ['3!6]  [}02Rl]         [gu:4]

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
function func() { 
	echo "The Flag: "; 
	for($i = 0; $i<32; $i++) 
		echo chr(0x41 + (($i ^ 0x12) % 0x19)); 
	echo "\n"; 
} 
func();

## Source

- Repository: `p4-team/ctf`
- Path: `2016-06-04-backdoor-ctf/crypto_crc/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-06-04-backdoor-ctf/crypto_crc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

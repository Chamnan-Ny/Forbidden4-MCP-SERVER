# copypasta 300

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3DE4DFFD09EE5E7`
> Repository: perfectblue/ctf-writeups
> Original path: 2017/csaw-hsf-2017/copypasta-300/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/copypasta-300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2017
**Difficulty:** 

## Description

we used volatility. next we get the clipboard. python vol.py -f xpsp3.vmem clipboard -v it seems to be ascii art, with a bit of text editor magic we can get the flag. <REDACTED_FLAG>

## Concept

we used volatility. next we get the clipboard. python vol.py -f xpsp3.vmem clipboard -v it seems to be ascii art, with a bit of text editor magic we can get the flag. <REDACTED_FLAG>

## Objective

Reproduce the documented solution for copypasta 300 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, volatility

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
python vol.py -f dmp.vmem imageinfo
Volatility Foundation Volatility Framework 2.6
INFO    : volatility.debug    : Determining profile based on KDBG search...
          Suggested Profile(s) : Win7SP1x86_23418, Win7SP0x86, Win7SP1x86
                     AS Layer1 : IA32PagedMemoryPae (Kernel AS)
                     AS Layer2 : FileAddressSpace (/home/shared/copy-pasta-300/CopyPasta.vmem)
                      PAE type : PAE
                           DTB : 0x185000L
                          KDBG : 0x82b47c30L
          Number of Processors : 1
     Image Type (Service Pack) : 1
                KPCR for CPU 0 : 0x82b48c00L
             KUSER_SHARED_DATA : 0xffdf0000L
           Image date and time : 2017-05-14 15:52:59 UTC+0000
     Image local date and time : 2017-05-14 08:52:59 -0700
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Session    WindowStation Format                 Handle Object     Data                                              
---------- ------------- ------------------ ---------- ---------- --------------------------------------------------
         1 WinSta0       CF_UNICODETEXT        0x6012f 0xfe880000                         ...               ``""---'
0xfe88000c  20 00 20 00 20 00 20 00 20 00 20 00 20 00 20 00   ................
0xfe88001c  20 00 20 00 20 00 20 00 20 00 20 00 20 00 20 00   ................
0xfe88002c  20 00 20 00 20 00 20 00 20 00 20 00 20 00 20 00   ................
0xfe88003c  20 00 20 00 20 00 20 00 20 00 20 00 20 00 20 00   ................
0xfe88004c  20 00 20 00 20 00 20 00 20 00 20 00 20 00 20 00   ................
0xfe88005c  20 00 20 00 20 00 5f 00 5f 00 5f 00 5f 00 5f 00   ......_._._._._.
0xfe88006c  0d 00 0a 00 20 00 20 00 20 00 20 00 20 00 20 00   ................
0xfe88007c  20 00 20 00 20 00 20 00 20 00 20 00 20 00 20 00   ................
0xfe88008c  20 00 20 00 20 00 20 00 20 00 20 00 20 00 20 00   ................
0xfe88009c  20 00 20 00 20 00 20 00 20 00 20 00 20 00 20 00   ................
0xfe8800ac  20 00 20 00 20 00 20 00 20 00 20 00 20 00 20 00

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2017/csaw-hsf-2017/copypasta-300/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/copypasta-300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# RCTF 2019

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E2E022D10BDEE4C6`
> Repository: balsn/ctf_writeup
> Original path: 20190518-rctf2019/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190518-rctf2019/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 20190518 Rctf 2019
**Difficulty:** 

## Description

use https://www.calormen.com/jslogo/ then you can get the flag easily.

## Concept

use https://www.calormen.com/jslogo/ then you can get the flag easily.

## Objective

Reproduce the documented solution for RCTF 2019 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- draw
- printer
- babyre1
- babyre1 (command 2)

## Tools

python, pwntools, objdump, file, openssl, sage

## Phases

### analysis: draw

use https://www.calormen.com/jslogo/ then you can get the flag easily.

**Expected:** cs pu lt 90 fd 500 rt 90 pd fd 100 rt 90 repeat 18[fd 5 rt 10] lt 135 fd 50 lt 135 pu bk 100 pd setcolor pick [ red orange yellow green blue violet ] repeat 18[fd 5 rt 10] rt 90 fd 60 rt 90 bk 30 rt 90 fd 60 pu lt 90 fd 100 pd rt 90 fd 50 bk 50 setcolor pick [ red orange yellow green blue violet ] lt 90 fd 50 rt 90 fd 50 pu fd 50 pd fd 25 bk 50 fd 25 rt 90 fd 50 pu setcolor pick [ red orange yellow green blue violet ] fd 100 rt 90 fd 30 rt 45 pd fd 50 bk 50 rt 90 fd 50 bk 100 fd 50 rt 45 pu fd 50 lt 90 pd fd 50 bk 50 rt 90 setcolor pick [ red orange yellow green blue violet ] fd 50 pu lt 90 fd 100 pd fd 50 rt 90 fd 25 bk 25 lt 90 bk 25 rt 90 fd 25 setcolor pick [ red orange yellow green blue violet ] pu fd 25 lt 90 bk 30 pd rt 90 fd 25 pu fd 25 lt 90 pd fd 50 bk 25 rt 90 fd 25 lt 90 fd 25 bk 50 pu bk 100 lt 90 setcolor pick [ red orange yellow green blue violet ] fd 100 pd rt 90 arc 360 20 pu rt 90 fd 50 pd arc 360 15 pu fd 15 setcolor pick [ red orange yellow green blue violet ] lt 90

### analysis: printer

First, Pull out the no.675 packet in Printer.pcapng You'll realize this is TSPL/TSPL2 language https://www.tscprinters.com/EN/DownloadFile/DownloadFileSupport/1010/TSPL\_TSPL2\_Programming.pdf?m\_id=4356&ReturnUrl=support%2Fsupport\_download%2FTDP-225%20Series there's two parts in the flag Flag part2 are two bitmap pictures convert the hex data to binary data then you'll get the flag part 2. combine two parts of flag: <REDACTED_FLAG>

Documented artifact:
BAR 348, 439, 2, 96
BAR 292, 535, 56, 2
BAR 300, 495, 48, 2
BAR 260, 447, 2, 88
BAR 204, 447, 56, 2
BAR 176, 447, 2, 96
BAR 116, 455, 2, 82
BAR 120, 479, 56, 2
BAR 44, 535, 48, 2
BAR 92, 455, 2, 80
BAR 20, 455, 72, 2
BAR 21, 455, 2, 40
BAR 21, 495, 24, 2
BAR 45, 479, 2, 16
BAR 36, 479, 16, 2
BAR 284, 391, 40, 2
BAR 324, 343, 2, 48
BAR 324, 287, 2, 32
BAR 276, 287, 48, 2
BAR 52, 311, 48, 2
BAR 284, 239, 48, 2
BAR 308, 183, 2, 56
BAR 148, 239, 48, 2
BAR 196, 191, 2, 48
BAR 148, 191, 48, 2
BAR 68, 191, 48, 2
BAR 76, 151, 40, 2
BAR 76, 119, 2, 32
BAR 76, 55, 2, 32
BAR 76, 55, 48, 2
BAR 112, 535, 64, 2
BAR 320, 343, 16, 2
BAR 320, 319, 16, 2
BAR 336, 319, 2, 24
BAR 56, 120, 24, 2
BAR 56, 87, 24, 2
BAR 56, 88, 2, 32
BAR 224, 247, 32, 2
BAR 256, 215, 2, 32
BAR 224, 215, 32, 2
BAR 224, 184, 2, 32
BAR 224, 191, 32, 2
BAR 272, 311, 2, 56
BAR 216, 367, 56, 2
BAR 216, 319, 2, 48
BAR 240, 318, 2, 49
BAR 184, 351, 2, 16
BAR 168, 351, 16, 2
BAR 168, 311, 2, 40
BAR 152, 351, 16, 2
BAR 152, 351, 2, 16

**Expected:** BITMAP 138,75,26,48,1

ffffffffffffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffffffffffffc3ffffffffffffffffffffffffffffffffffffffffffffffffffe7ffffffffffffffffffffffffffffffffffffffffffffffffffe7ffffffffffffffffffffffffffffffffffffffffffffffffffe7ffffffffffffffffffffffffffffffffffffffffffffffffffe7ffffffffffffffffffffffffffffffffffffffffffffffffffe7ffe3fffe1ffffffffff807c03c603fc07c07e0007f7ff01f8067ff007ff803fc07c03fff1ff1f04f8ff1ff1fff1fff3ffcff1f27fc7f1ff3e1ff1ff9ffff1ff1fc1fcff8ff1fff1fff3ffefe3f87f8ff9feff8ff1ff9ffff8ff1fc3fc7fcff1fff1fff1ffefc7fc7f9ff8fdffc7f1ff9ffff8ff1fc7fe3fc7f1fff1fff1ffefcffe7f1ff8f9ffc3f1ff9ffffc7f1fc7fe3fe3f1fff1fff0ffef8ffe7f1ff0fbffe3f1ff9ffffc7f1fc7fe3fe3f1fff1fff0ffef8ffe7e1ff8f3ffe3f1ff9ffffe3f1fc7fe3ff1f1fff1fff47fef8ffe7e3ff9f7ffe1f1ff9ffffe3f1fc7ff3ff8e1fff1fff47fef9ffe7e3ffffffff1f1ff9fffff1f1fc7ff3ff8c1fff1fff63fef9ffe7f1ffffffff1f1ff9fffff1f1fc7ff3ffc11fff1fff63fef9ffe7f1ffffffff1f1ff9fffff1f1fc7fe3ffe31fff1fff71fef9ffe7f1fffff
...
BITMAP 130,579,29,32,1

fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff

### analysis: babyre1

Our input will do some magic operation to become Bingo! if it matches the correct input Reverse from Bingo! to flag include include include char* data="0123456789abcdef"; unsigned char out[MD5_DIGEST_LENGTH]; int main(int argc,char argv){ char handle=dlopen("./babyre",RTLD_LAZY); char* code = *handle; void (*change)(char*,int,char*); change = code+0xce0; unsigned char buf[]="Bingo!\x00\x00"; for(int i=0,e=strlen(buf);i>4; int b = buf[i]&0xf; sol[5+i*2+0]=data[a]; sol[5+i*2+1]=data[b]; } MD5_CTX

Documented artifact:
### babyre2

* First, it uses xxtea to encrypt a string with your account as the key.
* Then, it uses your password and data to create another key. And decrypt the encrypted string with the second key.
* The following code is the pseudo-code to generate the second key.

**Expected:** * When the two keys are identical, you can get flag.
...
* Once you know that the first byte is `R`, you can easily construct the flag.
...
The challenge is about how to exfiltrate the cookie in such strict CSP. What's worse, the XSS payload will be prepend some js to prevent `document.location` redirection.
...
When trying to bypass `document.location` limitation, we found remote will send a DNS request and open a TCP connection (but not sending HTTP request). Thus it comes to us that maybe we can use DNS request to steal the cookie.

### analysis: babyre1 (command 2)

Our input will do some magic operation to become Bingo! if it matches the correct input Reverse from Bingo! to flag include include include char* data="0123456789abcdef"; unsigned char out[MD5_DIGEST_LENGTH]; int main(int argc,char argv){ char handle=dlopen("./babyre",RTLD_LAZY); char* code = *handle; void (*change)(char*,int,char*); change = code+0xce0; unsigned char buf[]="Bingo!\x00\x00"; for(int i=0,e=strlen(buf);i>4; int b = buf[i]&0xf; sol[5+i*2+0]=data[a]; sol[5+i*2+1]=data[b]; } MD5_CTX

Documented artifact:
### asm

* Install [riscv-gnu-toolchain](https://github.com/riscv/riscv-gnu-toolchain)
* Use `riscv64-unknown-linux-gnu-objdump` to extract riscv assembly code.
* There are two loops in main function. The first one encodes your input flag. And the second one compares yout input with encoded flag.
* The following is the pseudo-code of first loop.

**Expected:** * When the two keys are identical, you can get flag.
...
* Once you know that the first byte is `R`, you can easily construct the flag.
...
The challenge is about how to exfiltrate the cookie in such strict CSP. What's worse, the XSS payload will be prepend some js to prevent `document.location` redirection.
...
When trying to bypass `document.location` limitation, we found remote will send a DNS request and open a TCP connection (but not sending HTTP request). Thus it comes to us that maybe we can use DNS request to steal the cookie.

### analysis: babyre1 (command 3)

Our input will do some magic operation to become Bingo! if it matches the correct input Reverse from Bingo! to flag include include include char* data="0123456789abcdef"; unsigned char out[MD5_DIGEST_LENGTH]; int main(int argc,char argv){ char handle=dlopen("./babyre",RTLD_LAZY); char* code = *handle; void (*change)(char*,int,char*); change = code+0xce0; unsigned char buf[]="Bingo!\x00\x00"; for(int i=0,e=strlen(buf);i>4; int b = buf[i]&0xf; sol[5+i*2+0]=data[a]; sol[5+i*2+1]=data[b]; } MD5_CTX

Documented artifact:
### DontEatMe

* First, it will generate a maze. and you have to go to the destination.
* Use ollydbg, you can easily get the maze.

**Expected:** * When the two keys are identical, you can get flag.
...
* Once you know that the first byte is `R`, you can easily construct the flag.
...
The challenge is about how to exfiltrate the cookie in such strict CSP. What's worse, the XSS payload will be prepend some js to prevent `document.location` redirection.
...
When trying to bypass `document.location` limitation, we found remote will send a DNS request and open a TCP connection (but not sending HTTP request). Thus it comes to us that maybe we can use DNS request to steal the cookie.

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20190518-rctf2019/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190518-rctf2019/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

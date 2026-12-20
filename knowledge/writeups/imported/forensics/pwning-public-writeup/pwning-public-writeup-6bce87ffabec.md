# tftp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F4A2CEFFB8D14769`
> Repository: pwning/public-writeup
> Original path: hitcon2018/tftp/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/tftp/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Hitcon 2018
**Difficulty:** 

## Description

The challenge is a x86-64 Linux service implementing TFTP over TCP. The first bug we found was a potential stack buffer overflow in the function handling a read / write request (e.g. open a file). However, the stack buffer is passed in from the main function, which never returns, so we quickly gave up on this bug. While reviewing the code, we thought that the numerous calls to _syslog_ was odd and that one of them likely used an attacker-controlled format string. _syslog_, like the _printf_ family of functions, supports %n in the format string which can be used to write arbitrary values to an arbitrary address. We found that the error case for an unknown mode when handling a file request all

## Concept

The challenge is a x86-64 Linux service implementing TFTP over TCP. The first bug we found was a potential stack buffer overflow in the function handling a read / write request (e.g. open a file). However, the stack buffer is passed in from the main function, which never returns, so we quickly gave up on this bug. While reviewing the code, we thought that the numerous calls to _syslog_ was odd and that one of them likely used an attacker-controlled format string. _syslog_, like the _printf_ family of functions, supports %n in the format string which can be used to write arbitrary values to an arbitrary address. We found that the error case for an unknown mode when handling a file request all

## Objective

Reproduce the documented solution for tftp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- tftp
- tftp (command 2)

## Tools

file

## Phases

### analysis: tftp

The challenge is a x86-64 Linux service implementing TFTP over TCP. The first bug we found was a potential stack buffer overflow in the function handling a read / write request (e.g. open a file). However, the stack buffer is passed in from the main function, which never returns, so we quickly gave up on this bug. While reviewing the code, we thought that the numerous calls to _syslog_ was odd and that one of them likely used an attacker-controlled format string. _syslog_, like the _printf_ fami

```c
sprintf(state->pkt.msg, "unknown mode %s", state->mode);
    qmemcpy(&v30, &state->pkt, sizeof(v30));
    send_error(v30);
    syslog(3, state->pkt.msg);
```

**Expected:** returns, so we quickly gave up on this bug.

### analysis: tftp (command 2)

The challenge is a x86-64 Linux service implementing TFTP over TCP. The first bug we found was a potential stack buffer overflow in the function handling a read / write request (e.g. open a file). However, the stack buffer is passed in from the main function, which never returns, so we quickly gave up on this bug. While reviewing the code, we thought that the numerous calls to _syslog_ was odd and that one of them likely used an attacker-controlled format string. _syslog_, like the _printf_ fami

Documented artifact:
00000000 state           struc ; (sizeof=0x35C, align=0x4, mappedto_8)
00000000 direction       db ?
...
00000008 next_time       dq ?
00000010 filename        db 256 dup(?)
00000110 current_file    dq ?                    ; offset
00000118 opening_filename dq ?                   ; offset
00000120 mode            dq ?                    ; offset
00000128 curpos          dd ?
0000012C blksize         dd ?
00000130 delay           dd ?
00000134 num_processed   dd ?
00000138 last_blk        dw ?
0000013A next_blk        dw ?
0000013C input_size      dd ?                    ;
00000140 pkt1_datasize   dw ?
00000142 pkt2_datasize   dw ?
00000144 pkt_length      dd ?
00000148 pkt1            dq ?                    ; offset
00000150 pkt2            dq ?                    ; offset
00000158 pkt             error_packet ?

**Expected:** returns, so we quickly gave up on this bug.

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2018/tftp/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/tftp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

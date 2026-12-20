# pwn 200 kiuar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCA2823E3F104566`
> Repository: p4-team/ctf
> Original path: 2016-02-05-sharif/pwn_200_kiuar/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/pwn_200_kiuar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** 2016 02 05 Sharif
**Difficulty:** 

## Description

telnet ctf.sharif.edu 12432 ENG PL First thing we receive in this task is request for proof of work - so we had to write a quick script calculating it for us. After submitting it, we receive some non-ASCII bytes and a message telling us we have 10s to reply. Saving those unknown bytes to file and checking it using file command, we find it's a zlib-compressed data: Send your QR code:. Sending anything afterwards tells us that we need to send exactly 200 bytes - and if we do it, the message tells us that the input is not properly compressed. Finally, when we send zlib-compressed string "aaa" padded with zeros to 200 bytes, we receive Sorry, no decode delegate for this image :|. Googling this m

## Concept

telnet ctf.sharif.edu 12432 ENG PL First thing we receive in this task is request for proof of work - so we had to write a quick script calculating it for us. After submitting it, we receive some non-ASCII bytes and a message telling us we have 10s to reply. Saving those unknown bytes to file and checking it using file command, we find it's a zlib-compressed data: Send your QR code:. Sending anything afterwards tells us that we need to send exactly 200 bytes - and if we do it, the message tells us that the input is not properly compressed. Finally, when we send zlib-compressed string "aaa" padded with zeros to 200 bytes, we receive Sorry, no decode delegate for this image :|. Googling this m

## Objective

Reproduce the documented solution for pwn 200 kiuar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Kiuar (pwn, 200p)

## Tools

file

## Phases

### analysis: Kiuar (pwn, 200p)

telnet ctf.sharif.edu 12432 ENG PL First thing we receive in this task is request for proof of work - so we had to write a quick script calculating it for us. After submitting it, we receive some non-ASCII bytes and a message telling us we have 10s to reply. Saving those unknown bytes to file and checking it using file command, we find it's a zlib-compressed data: Send your QR code:. Sending anything afterwards tells us that we need to send exactly 200 bytes - and if we do it, the message tells

**Expected:** Processing the received command...
The output of your command is large, I only send 18 bytes of it :P 
Sorry, command not
...
Processing the received command...
The output of your command is large, I only send 18 bytes of it :P 
Sorry, command not

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-05-sharif/pwn_200_kiuar/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/pwn_200_kiuar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

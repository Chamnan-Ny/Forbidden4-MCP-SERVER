# X-Wing Part 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3576049C56DAEF4E`
> Repository: ByteBandits/writeups
> Original path: b01lers-ctf-2020/pwn/xwing_part1/jaiverma/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/b01lers-ctf-2020/pwn/xwing_part1/jaiverma/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** B 01 Lers CTF 2020
**Difficulty:** 

## Description

Public b 01 lers ctf 2020 write-up for X-Wing Part 1.

## Concept

Reproduce the documented solution for X-Wing Part 1 and recover the flag.

## Objective

Reproduce the documented solution for X-Wing Part 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
FROM archlinux:20200106

# Change example to the name of your challenge.
ENV USER xwing

WORKDIR /home/$USER

RUN useradd -ms /bin/bash $USER
RUN pacman -Sy gcc make xinetd --noconfirm

COPY $USER.xinetd /etc/rc.d/$USER
COPY $USER.c /home/$USER/
COPY memdump.c /home/$USER/
COPY memdump.h /home/$USER/
COPY $USER.Makefile /home/$USER/Makefile
COPY $USER.sh /home/$USER/$USER.sh
COPY flag1.txt /home/$USER/flag1.txt
COPY flag2.txt /home/$USER/flag2.txt
COPY flag3.txt /home/$USER/flag3.txt
COPY flag4.txt /home/$USER/flag4.txt

RUN make -C /home/$USER/

RUN chown -R root:$USER /home/$USER
RUN chmod -R 550 /home/$USER
RUN chmod -x /home/$USER/flag1.txt
RUN chmod -x /home/$USER/flag2.txt
RUN chmod -x /home/$USER/flag3.txt
RUN chmod -x /home/$USER/flag4.txt
RUN touch /var/log/xinetdlog

# TODO: Change 1337 to your challenge port
EXPOSE 1337

CMD xinetd -f /etc/rc.d/$USER && sleep 2 && tail -f /var/log/xinetdlog

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
X-Wing Control Panel
User:                    Luke Skywalker
Droid:                   R2-D2
Callsign:                Red 5
Ship Status:             Critical
Destination:             Death Star
Distance Remaining:      9999960
Speed:                   10
Hyperdrive:              Off

Fly to the Death Star. 

>
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

## Source

- Repository: `ByteBandits/writeups`
- Path: `b01lers-ctf-2020/pwn/xwing_part1/jaiverma/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/b01lers-ctf-2020/pwn/xwing_part1/jaiverma/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Lazy SysAdmin 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51462950A8BA2C32`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Forensics/LazySysAdmin2/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Forensics/LazySysAdmin2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

quick-win : hunt for persistency check writable directory :> /tmp hmmn, wrapper_script.sh and script.sh what is the content retrieve ? Flag : <REDACTED_FLAG>

## Concept

quick-win : hunt for persistency check writable directory :> /tmp hmmn, wrapper_script.sh and script.sh what is the content retrieve ? Flag : <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Lazy SysAdmin 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

curl

## Phases

### exploitation: Solve

quick-win : hunt for persistency check writable directory :> /tmp hmmn, wrapper_script.sh and script.sh what is the content retrieve ? Flag : <REDACTED_FLAG>

```bash
unzip server-SX03.zip
sudo mkdir /mnt/server-SX03
sudo mount -o loop server-SX03.iso /mnt/server-SX03
```

### exploitation: Solve (command 2)

quick-win : hunt for persistency check writable directory :> /tmp hmmn, wrapper_script.sh and script.sh what is the content retrieve ? Flag : <REDACTED_FLAG>

```bash
sudo ls /mnt/server-SX03
snap-private-tmp
systemd-private-348526c591fc4c6daf7854122ed5d559-colord.service-K1yBYk
systemd-private-348526c591fc4c6daf7854122ed5d559-ModemManager.service-qxPu3A
systemd-private-348526c591fc4c6daf7854122ed5d559-polkit.service-aJ9Bgg
systemd-private-348526c591fc4c6daf7854122ed5d559-power-profiles-daemon.service-j7judX
systemd-private-348526c591fc4c6daf7854122ed5d559-switcheroo-control.service-rUsVHb
systemd-private-348526c591fc4c6daf7854122ed5d559-systemd-logind.service-Pfep5n
systemd-private-348526c591fc4c6daf7854122ed5d559-systemd-oomd.service-gGR3oq
systemd-private-348526c591fc4c6daf7854122ed5d559-systemd-resolved.service-IIGfmC
systemd-private-348526c591fc4c6daf7854122ed5d559-systemd-timesyncd.service-jjkCdJ
systemd-private-348526c591fc4c6daf7854122ed5d559-upower.service-L8E8ug

sudo ls -a /mnt/server-SX03
.
..
.font-unix
.ICE-unix
.script.sh
snap-private-tmp
systemd-private-348526c591fc4c6daf7854122ed5d559-colord.service-K1yBYk
systemd-private-348526c591fc4c6daf7854122ed5d559-ModemManager.service-qxPu3A
systemd-private-348526c591fc4c6daf7854122ed5d559-polkit.service-aJ9Bgg
systemd-private-348526c591fc4c6daf7854122ed5d559-power-profiles-daemon.service-j7judX
systemd-private-348526c591fc4c6daf7854122ed5d559-switcheroo-control.service-rUsVHb
systemd-private-348526c591fc4c6daf7854122ed5d559-systemd-logind.service-Pfep5n
systemd-private-348526c591fc4c6daf7854122ed5d559-systemd-oomd.service-gGR3oq
systemd-private-348526c591fc4c6daf7854122ed5d559-systemd-resolved.service-IIGfmC
systemd-private-348526c591fc4c6daf7854122ed5d559-systemd-timesyncd.service-jjkCdJ
systemd-private-348526c591fc4c6daf7854122ed5d559-upower.service-L8E8ug
.wrapper_script.sh
.X0-lock
.X1024-lock
.X1025-lock
.X11-unix
.X1-lock
.XIM-unix
```

### exploitation: Solve (command 3)

quick-win : hunt for persistency check writable directory :> /tmp hmmn, wrapper_script.sh and script.sh what is the content retrieve ? Flag : <REDACTED_FLAG>

```bash
cat /mnt/clean/tmp/.wrapper_script.sh
#!/bin/bash

while true; do
  # Your main script code here
  /tmp/.script.sh

  # Wait for 15 seconds before running again
  sleep 15
done
```

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Forensics/LazySysAdmin2/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Forensics/LazySysAdmin2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

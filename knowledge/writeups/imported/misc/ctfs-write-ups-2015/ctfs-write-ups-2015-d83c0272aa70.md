# Cyber Security Challenge 2015: Nviso Vault

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93EE90202BEF3AA7`
> Repository: ctfs/write-ups-2015
> Original path: cyber-security-challenge-2015/mobile-application-security/nviso-vault/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/mobile-application-security/nviso-vault/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Security Challenge 2015
**Difficulty:** 

## Description

Category: Mobile Application Security Points: 50 Description: One of our programmers made a Vault that is used to store sensitive information. He says it’s safe, but come on, the application *must* be leaking information somewhere… right? NvisoVault.apk

## Concept

Category: Mobile Application Security Points: 50 Description: One of our programmers made a Vault that is used to store sensitive information. He says it’s safe, but come on, the application *must* be leaking information somewhere… right? NvisoVault.apk

## Objective

Reproduce the documented solution for Cyber Security Challenge 2015: Nviso Vault and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

file, strace

## Phases

### analysis: Write-up

First, create an emulator (like Google's AVD or Genymotion) and install the application. The easiest way to solve this challenge is to run strace on the application. In order for strace to work, you need to know the PID, so let's get that first:

Documented artifact:
ComputerJ:NvisoVault jbeckers$ adb install -r NvisoVault.apk 
7869 KB/s (109363 bytes in 0.013s)
	pkg: /data/local/tmp/NvisoVault.apk
Success
ComputerJ:NvisoVault jbeckers$

**Expected:** ComputerJ:NvisoVault jbeckers$ adb shell
root@vbox86p:/ # ps | grep vault                                               
u0_a59    2568  1240  579356 39396 ffffffff b76cc07b S be.nviso.nvisovault

### analysis: Write-up (command 2)

First, create an emulator (like Google's AVD or Genymotion) and install the application. The easiest way to solve this challenge is to run strace on the application. In order for strace to work, you need to know the PID, so let's get that first:

Documented artifact:
root@vbox86p:/ # ps | grep vault                                               
u0_a59    2605  1240  575216 36544 ffffffff b76cba23 S be.nviso.nvisovault
root@vbox86p:/ # strace -p 2605
Process 2605 attached - interrupt to quit
clock_gettime(CLOCK_MONOTONIC, {1735, 201662416}) = 0
...
access("Decoding data with password ?\200\230I_love_panda_bears?\200\231", F_OK) = -1 ENOENT (No such file or directory)
...

**Expected:** ComputerJ:NvisoVault jbeckers$ adb shell
root@vbox86p:/ # ps | grep vault                                               
u0_a59    2568  1240  579356 39396 ffffffff b76cc07b S be.nviso.nvisovault

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `cyber-security-challenge-2015/mobile-application-security/nviso-vault/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/mobile-application-security/nviso-vault/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Secret of the Polyglot - picoCTF 2024 - HackMD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-88F396A42594E1ED`
> Repository: url/hackmd-io-fe8d2bbd6f
> Original path: https://hackmd.io/@mochimamrifai/HybAzHg3A
> Source: https://hackmd.io/@mochimamrifai/HybAzHg3A
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The Network Operations Center (NOC) of your local institution picked up a suspicious file, they're getting conflicting information on what type of file it is. They've brought you in as an external expert to examine the file. Can you extract all the information from this strange file? Download the suspicious file here.

## Concept

The Network Operations Center (NOC) of your local institution picked up a suspicious file, they're getting conflicting information on what type of file it is. They've brought you in as an external expert to examine the file. Can you extract all the information from this strange file? Download the suspicious file here.

## Objective

Reproduce the documented solution for Secret of the Polyglot - picoCTF 2024 - HackMD and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file, binwalk, exiftool

## Phases

### exploitation: Solution

The first thing to check from the attachment file is to determine the file type. To do that we can use file command. Using file command, we know that the file type of this file is png not pdf. Let's change the file extension of this file. Let's open the file. We can see the flag by opening this file, but it's not complete. Let's find more information from this file by executing exiftool command to see about its metadata. After executing the command, my curiosity is directed to the part where the

```bash
file flag2of2-final.pdf
```

**Expected:** shows as ASCII text.

### exploitation: Solution (command 2)

The first thing to check from the attachment file is to determine the file type. To do that we can use file command. Using file command, we know that the file type of this file is png not pdf. Let's change the file extension of this file. Let's open the file. We can see the flag by opening this file, but it's not complete. Let's find more information from this file by executing exiftool command to see about its metadata. After executing the command, my curiosity is directed to the part where the

```bash
exiftool flag2of2-final.png
```

**Expected:** shows as ASCII text.

### exploitation: Solution (command 3)

The first thing to check from the attachment file is to determine the file type. To do that we can use file command. Using file command, we know that the file type of this file is png not pdf. Let's change the file extension of this file. Let's open the file. We can see the flag by opening this file, but it's not complete. Let's find more information from this file by executing exiftool command to see about its metadata. After executing the command, my curiosity is directed to the part where the

```bash
xxd flag2of2-final.png | less
```

**Expected:** shows as ASCII text.

## Source

- Repository: `url/hackmd-io-fe8d2bbd6f`
- Path: `https://hackmd.io/@mochimamrifai/HybAzHg3A`
- Commit: ``
- URL: https://hackmd.io/@mochimamrifai/HybAzHg3A

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

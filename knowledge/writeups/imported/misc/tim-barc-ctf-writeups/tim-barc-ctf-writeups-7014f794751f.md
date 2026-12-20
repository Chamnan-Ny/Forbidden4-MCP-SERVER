# Bengin

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4559A391E950E95F`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/benign.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/benign.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This is another easy question to answer, we can just search for the executable (benign.exe) which results in one event: The answer is 2022-03-04. Which third-party site was accessed to download the malicious payload? We already know the answer to this question based off of the command line argument entered 3 questions ago: controlc.com is the answer. What is the name of the file that was saved on the host machine from the C2 server during the post-exploitation phase? benign.exe (see the above questions). The suspicious file downloaded from the C2 server contained malicious content with the pattern <REDACTED_FLAG>; what is that pattern? For some reason cloudflare was blocking my request to access t

## Concept

This is another easy question to answer, we can just search for the executable (benign.exe) which results in one event: The answer is 2022-03-04. Which third-party site was accessed to download the malicious payload? We already know the answer to this question based off of the command line argument entered 3 questions ago: controlc.com is the answer. What is the name of the file that was saved on the host machine from the C2 server during the post-exploitation phase? benign.exe (see the above questions). The suspicious file downloaded from the C2 server contained malicious content with the pattern <REDACTED_FLAG>; what is that pattern? For some reason cloudflare was blocking my request to access t

## Objective

Reproduce the documented solution for Bengin and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** o

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** o

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** o

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** o

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** o

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/benign.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/benign.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

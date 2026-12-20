# Objective 6 – Splunk Challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-85AE4AB9FDB1E704`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2020
> Original path: OBJECTIVE 06 - Splunk Challenge.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2020/blob/852cc6862fa2ff05ca75b8c80d0c1854915eb7a1/OBJECTIVE%2006%20-%20Splunk%20Challenge.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2020
**Difficulty:** 

## Description

Access the Splunk terminal in the Great Room. What is the name of the adversary group that Santa feared would attack KringleCon?

## Concept

Access the Splunk terminal in the Great Room. What is the name of the adversary group that Santa feared would attack KringleCon?

## Objective

Reproduce the documented solution for Objective 6 – Splunk Challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE:
- PROCEDURE: (command 2)
- PROCEDURE: (command 3)

## Tools

file

## Phases

### analysis: PROCEDURE:

This challenge was quite frustrating for me, as I had no idea of what Splunk is and no experience using it at all, and I couldn’t really understand why some of the filters I was using weren’t giving me any results at all. Nevertheless it was a massive learning experience and the sense of satisfaction having completed it successfully was immense 😄 Question 1 How many distinct MITRE ATT&CK techniques did Alice emulate? Ans: 26* Question 2 What are the names of the two indexes that contain the resu

Documented artifact:
¦ tstats count where index=* by index

### analysis: PROCEDURE: (command 2)

This challenge was quite frustrating for me, as I had no idea of what Splunk is and no experience using it at all, and I couldn’t really understand why some of the filters I was using weren’t giving me any results at all. Nevertheless it was a massive learning experience and the sense of satisfaction having completed it successfully was immense 😄 Question 1 How many distinct MITRE ATT&CK techniques did Alice emulate? Ans: 26* Question 2 What are the names of the two indexes that contain the resu

Documented artifact:
| tstats count where index=* by index 
| search index=T1059.003*

### analysis: PROCEDURE: (command 3)

This challenge was quite frustrating for me, as I had no idea of what Splunk is and no experience using it at all, and I couldn’t really understand why some of the filters I was using weren’t giving me any results at all. Nevertheless it was a massive learning experience and the sense of satisfaction having completed it successfully was immense 😄 Question 1 How many distinct MITRE ATT&CK techniques did Alice emulate? Ans: 26* Question 2 What are the names of the two indexes that contain the resu

Documented artifact:
| index = attack
| search OSTAP

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2020`
- Path: `OBJECTIVE 06 - Splunk Challenge.md`
- Commit: `852cc6862fa2ff05ca75b8c80d0c1854915eb7a1`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2020/blob/852cc6862fa2ff05ca75b8c80d0c1854915eb7a1/OBJECTIVE%2006%20-%20Splunk%20Challenge.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

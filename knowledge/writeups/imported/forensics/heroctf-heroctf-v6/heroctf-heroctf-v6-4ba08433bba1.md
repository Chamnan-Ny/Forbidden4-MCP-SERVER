# Transformers #1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0911A8E397541AB8`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Forensics/Transformers_1/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Forensics/Transformers_1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

A suspicious file has been found on one of your employee's workstations. He apparently retrieved the .iso file from an e-mail attachment... Find the file contained in the iso, identify the file type and calculate its sha256 fingerprint. /!\ WARNING : The content in this challenge can harm your workstation, pls use a sandbox. ZIP password: <REDACTED_SECRET> Flag : <REDACTED_FLAG> Example : <REDACTED_FLAG>

## Concept

A suspicious file has been found on one of your employee's workstations. He apparently retrieved the .iso file from an e-mail attachment... Find the file contained in the iso, identify the file type and calculate its sha256 fingerprint. /!\ WARNING : The content in this challenge can harm your workstation, pls use a sandbox. ZIP password: <REDACTED_SECRET> Flag : <REDACTED_FLAG> Example : <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Transformers #1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

Create a temporary directory to mount the iso file inside and browse file One file is found. Now calculate the hash (sha256) flag : <REDACTED_FLAG>

Documented artifact:
$ mkdir tmp
$ sudo mount ./LINK_FILE_Analysis/img/monthly-report-S3-2024.iso ./tmp
$ ls ./tmp
Document.lnk

**Expected:** $ sha256sum ./tmp/Document.lnk 
c3bb38b34c7dfbb1e9e9d588d77f32505184c79cd3628a70ee6df6061e128f3e  tmp/Document.lnk

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Forensics/Transformers_1/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Forensics/Transformers_1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

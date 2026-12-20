# Chocolate Factory

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0B2D897C45719DF`
> Repository: munazzir/Tryhackme-Writeup
> Original path: Chocolate-Factory.md
> Source: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Chocolate-Factory.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Write-up for Tryhackme room name Chocolate Factory. Difficulty Level - Easy Start with Nmap scan as usual. FTP login allow anonymous login, so we can log in and check for available files. download the "gum\_room.jpg" and extract the data inside the image. as name mention content is base64 encoded. to decode this command looks like it is "/etc/passwd" file. using john we can easily crack the hash when we try to login SSH with these credential it won't work, we need to login in web site using this credential. when we login to website it let enter commands, using that we can easily get a reverse shell. when you login you can see couple of files, the important one is key\_rev\_key. type Stings command to see available strings. In charlie home directory we will find SSH private and public key, copy private key to local PC and login using SSH.

## Concept

Write-up for Tryhackme room name Chocolate Factory. Difficulty Level - Easy Start with Nmap scan as usual. FTP login allow anonymous login, so we can log in and check for available files. download the "gum\_room.jpg" and extract the data inside the image. as name mention content is base64 encoded. to decode this command looks like it is "/etc/passwd" file. using john we can easily crack the hash when we try to login SSH with these credential it won't work, we need to login in web site using this credential. when we login to website it let enter commands, using that we can easily get a reverse shell. when you login you can see couple of files, the important one is key\_rev\_key. type Stings command to see available strings. In charlie home directory we will find SSH private and public key, copy private key to local PC and login using SSH.

## Objective

Reproduce the documented solution for Chocolate Factory and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Privilege Escalation

## Tools

nmap, strings, file, john

## Phases

### privilege_escalation: Privilege Escalation

initial information gather with available tools using VI we can easily escalate you can view methods in here GTFO.

**Expected:** sudo vi -c ':!/bin/sh' /dev/null

## Source

- Repository: `munazzir/Tryhackme-Writeup`
- Path: `Chocolate-Factory.md`
- Commit: `f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e`
- URL: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Chocolate-Factory.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

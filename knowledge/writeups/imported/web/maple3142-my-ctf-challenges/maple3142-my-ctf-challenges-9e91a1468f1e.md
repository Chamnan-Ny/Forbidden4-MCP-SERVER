# RClonE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB06847559D7038B`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2024/RClonE/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/RClonE/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `csrf`
**Platform:** HITCON CTF 2024
**Difficulty:** 

## Description

Rclone is a CLI that syncs your files to various cloud storage. But do you know it also have a built-in web UI?

## Concept

Rclone is a CLI that syncs your files to various cloud storage. But do you know it also have a built-in web UI?

## Objective

Reproduce the documented solution for RClonE and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Note that rclone rcd is authenticated using HTTP Basic Auth, so you can use CSRF to make GET or POST request to the rclone service, and try to gain RCE from it. We can use POST /config/create to create any rclone remote, and one of them is SFTP, which supports specifying a ssh command to execute. So all you need is to: 1. Create a new SFTP remote with desired command to execute in the ssh field. 2. Trigger any file operations (e.g. list) on it and it will run the command. The only problem is tha

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2024/RClonE/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/RClonE/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

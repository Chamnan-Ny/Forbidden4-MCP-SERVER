# Fortnite 2 500 - Malware Analysis Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-098A5D5AF7439105`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Malware Analysis/Fortnite 2/readme.md
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Malware%20Analysis/Fortnite%202/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

For this task, I want you to observe the malware execution and see its behaviour. This malware is the same one as Fortnite task, it just has a slightly different behaviour. You're not supposed to reverse it as it'll ruin the fun, instead setup a simple local server that listens to the specified IP/port number. Flagformat: <REDACTED_FLAG> (Note: the easter egg is a special interaction for the malware whenever you type in "securinets") (Malware infos: IP: 127.0.0.1, Port: 14789)

## Concept

This challenge is a continuation of the last one. The player here will have as a goal to focus on the malware behavior, and, in a nutshell, be on the exploiting side of the malware instead of the victim, to get the actual output of the keylogger and observe it in action. To summarize, you should set up a local server to listen on the provided tcp port, execute the malware, and, just start typing on your keyboard. after typing some characters and reaching the buffer size, you should be able to see the exact keys that you pressed on the server's output. Getting the buffer size now will be as simple as counting the number of chars, and, do not forget the null byte sent along the string. so, it'

## Objective

Reproduce the documented solution for Fortnite 2 500 - Malware Analysis Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis

## Tools

python

## Phases

### analysis: Analysis

This challenge is a continuation of the last one. The player here will have as a goal to focus on the malware behavior, and, in a nutshell, be on the exploiting side of the malware instead of the victim, to get the actual output of the keylogger and observe it in action. To summarize, you should set up a local server to listen on the provided tcp port, execute the malware, and, just start typing on your keyboard. after typing some characters and reaching the buffer size, you should be able to se

**Expected:** output of the keylogger and observe it in action.

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Malware Analysis/Fortnite 2/readme.md`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Malware%20Analysis/Fortnite%202/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

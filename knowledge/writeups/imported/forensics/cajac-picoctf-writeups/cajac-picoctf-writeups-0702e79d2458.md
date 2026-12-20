# Binary Search

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9131E3661AC770C0`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/General_Skills/Binary_Search.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/General_Skills/Binary_Search.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/442

## Concept

Challenge link: https://learn.cylabacademy.org/library/442

## Objective

Reproduce the documented solution for Binary Search and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Manual solution
- Manual solution (command 2)

## Tools

john

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/442

**Expected:** Level: Easy
Points: 100
Tags: picoCTF 2024, General Skills, shell, browser_webshell_solvable, ls
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: JEFFERY JOHN

Description:
Want to play a game? As you use more of the shell, you might be interested in how they work! 

Binary search is a classic algorithm used to quickly find an item in a sorted list. 
Can you find the flag? You'll have 1000 possibilities and only 10 guesses.

Cyber security often has a huge amount of data to look through - from logs, vulnerability reports, 
and forensics. Practicing the fundamentals manually might help you in the future when you have to 
write your own tools!

You can download the challenge files here:
challenge.zip

ssh -p 55705 ctf-player@atlas.picoctf.net
Using the password 83dcefb7. Accept the fingerprint with yes, and ls once connected to begin. 
Remember, in a shell, passwords are hidden!

Hints:
1. Have you ever played hot or cold? Binary search is a bit like that.
2. You have a ve

### exploitation: Manual solution

We connect with SSH and start with an initial guess of 500 Then we take half of the previous guess and add it to the lower or upper start value depending on if the random number is Lower or Higher And there we have the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/General_Skills/Binary_Search]
└─$ ssh -p 55705 ctf-player@atlas.picoctf.net
The authenticity of host '[atlas.picoctf.net]:55705 ([{target_ip}]:55705)' can't be established.
ED25519 key fingerprint is SHA256:M8hXanE8l/Yzfs8iuxNsuFL4vCzCKEIlM/3hpO13tfQ.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[atlas.picoctf.net]:55705' (ED25519) to the list of known hosts.
ctf-player@atlas.picoctf.net's password:
<REDACTED_SECRET> to the Binary Search Game!
I'm thinking of a number between 1 and 1000.
Enter your guess: 500
```

### exploitation: Manual solution (command 2)

We connect with SSH and start with an initial guess of 500 Then we take half of the previous guess and add it to the lower or upper start value depending on if the random number is Lower or Higher And there we have the flag. For additional information, please see the references below.

```bash
Enter your guess: 500
Lower! Try again.
Enter your guess: 250
Higher! Try again.
Enter your guess: 375
Lower! Try again.
Enter your guess: 312
Lower! Try again.
Enter your guess: 281
Lower! Try again.
Enter your guess: 265
Lower! Try again.
Enter your guess: 257
Higher! Try again.
Enter your guess: 261
Higher! Try again.
Enter your guess: 263
Higher! Try again.
Enter your guess: 264
Congratulations! You guessed the correct number: 264
Here's your flag: <REDACTED_FLAG>
Connection to atlas.picoctf.net closed.
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/General_Skills/Binary_Search.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/General_Skills/Binary_Search.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Frosteau Busy With Vim (THM Advent of Cyber '23 Side Quest 3 Difficulty: Insane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-563311DE62DEE779`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_THM_AOC_Side_Quests/frosteau_busy_with_vim/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_THM_AOC_Side_Quests/frosteau_busy_with_vim/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2023 THM AOC Side Quests
**Difficulty:** 

## Description

To find the QR code that leads to this challenge you need to complete the task in Day 11 (Active Directory Jingle Bells, Shadow Spells) of THM Advent of Cyber '23. 1. While still logged in as Van Sprinkles, look through the files and directories available. Cat the chatlogs to see the message history between Van Sprinkles and his boss. Boss: Ah, that will do well enough Van Sprinkles: But I thought the company was called Best Frostlingval Company or something. Are you sure this works? Boss: Yes yes yes! It's perfect! And stop sending screenshots of your full screen. You may end up leaking stuff! Van Sprinkles: Sorry boss! Won't happen again. Hey, I think the logo is upside down Boss: Shouldn'

## Concept

To find the QR code that leads to this challenge you need to complete the task in Day 11 (Active Directory Jingle Bells, Shadow Spells) of THM Advent of Cyber '23. 1. While still logged in as Van Sprinkles, look through the files and directories available. Cat the chatlogs to see the message history between Van Sprinkles and his boss. Boss: Ah, that will do well enough Van Sprinkles: But I thought the company was called Best Frostlingval Company or something. Are you sure this works? Boss: Yes yes yes! It's perfect! And stop sending screenshots of your full screen. You may end up leaking stuff! Van Sprinkles: Sorry boss! Won't happen again. Hey, I think the logo is upside down Boss: Shouldn'

## Objective

Reproduce the documented solution for Frosteau Busy With Vim (THM Advent of Cyber '23 Side Quest 3 Difficulty: Insane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Finding the QR Code
- Finding the QR Code (command 2)
- Finding the QR Code (command 3)

## Tools

nmap, file, docker

## Phases

### analysis: Finding the QR Code

To find the QR code that leads to this challenge you need to complete the task in Day 11 (Active Directory Jingle Bells, Shadow Spells) of THM Advent of Cyber '23. 1. While still logged in as Van Sprinkles, look through the files and directories available. Cat the chatlogs to see the message history between Van Sprinkles and his boss. Boss: Ah, that will do well enough Van Sprinkles: But I thought the company was called Best Frostlingval Company or something. Are you sure this works? Boss: Yes y

Documented artifact:
2. In the chatlog_files directory you will find the images from the above chat, including the cropped screenshot.
3. Download the screenshots and note the sizes. You will need to resize the cropped image back to it's original size to see the QR code.
4. I used [Acropalypse-Multi-Tool](https://github.com/frankthetank-music/Acropalypse-Multi-Tool) to resize the cropped image.

  

5. Scan the QR code and you are in! Welcome to [Frosteau Busy With Vim](https://tryhackme.com/room/busyvimfrosteau)!

## Frosteau Busy With Vim Introduction

  

Heh, well done! You've clawed your way through the CyberPolice's outer defenses. But don't get too cozy yet, you're still a pup in this pack with only limited reach in their network. If you wanna run with the big yetis, you gotta ice Frosteau's machine. That's where the juicy bits hide, all those case files, the whole stash. With that, you'll be howlin' with insight into their network. But keep your eyes peeled; Frosteau's no lon

**Expected:** At this point I decided to try a reverse shell using metasploit in order to get a prompt outside of vim.

### analysis: Finding the QR Code (command 2)

To find the QR code that leads to this challenge you need to complete the task in Day 11 (Active Directory Jingle Bells, Shadow Spells) of THM Advent of Cyber '23. 1. While still logged in as Van Sprinkles, look through the files and directories available. Cat the chatlogs to see the message history between Van Sprinkles and his boss. Boss: Ah, that will do well enough Van Sprinkles: But I thought the company was called Best Frostlingval Company or something. Are you sure this works? Boss: Yes y

Documented artifact:
We have several ports to check out. Let's start with the most obvious and go to port 80 in a browser.
No web service set up.

Not enough info to get into SSH on 22.
telnet on 8065 kicks you right out.
ftp on 8075 has anonymous login - a good target
telnet on 8085 opens directly into vim - another good target
telnet on 8095 opens directly in nano - and yet another good target

Let's start with ftp. Logging in as anonymous takes you into an unknown directory that contains flags 1 and 2.

  

Cat flag 1 for the first flag  

Cat flag 2 and you see `echo $FLAG2`

Telnet into 8085 and run `:echo $FLAG2` in vim for your second flag.

Things found within vim:

**Expected:** At this point I decided to try a reverse shell using metasploit in order to get a prompt outside of vim.

### analysis: Finding the QR Code (command 3)

To find the QR code that leads to this challenge you need to complete the task in Day 11 (Active Directory Jingle Bells, Shadow Spells) of THM Advent of Cyber '23. 1. While still logged in as Van Sprinkles, look through the files and directories available. Cat the chatlogs to see the message history between Van Sprinkles and his boss. Boss: Ah, that will do well enough Van Sprinkles: But I thought the company was called Best Frostlingval Company or something. Are you sure this works? Boss: Yes y

Documented artifact:

  

You now have a shell. 

Searching for .txt files gives you the third flag, `/root/flag-3-of-4.txt`.

  

After a LOT more searching I determined that there must be another docker container we have to access. Doing a process search for dockerd shows you another user besides ubuntu with dockerd, root.

  

With this information I was able to find flag 4 and yetikey3.

**Expected:** At this point I decided to try a reverse shell using metasploit in order to get a prompt outside of vim.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_THM_AOC_Side_Quests/frosteau_busy_with_vim/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_THM_AOC_Side_Quests/frosteau_busy_with_vim/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

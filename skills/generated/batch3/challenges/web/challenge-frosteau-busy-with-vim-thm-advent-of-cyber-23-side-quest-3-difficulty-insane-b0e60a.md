---
id: challenge-frosteau-busy-with-vim-thm-advent-of-cyber-23-side-quest-3-difficulty-insane-b0e60a
name: Frosteau Busy With Vim (THM Advent of Cyber '23 Side Quest 3 Difficulty: Insane)
description: To find the QR code that leads to this challenge you need to complete the task in Day 11 (Active Directory Jingle Bells, Shadow Spells) of THM Advent of Cyber '23. 1. While still logged in as Van Sprinkles, look through the files and directories available. Cat the chatlogs to see the message history between Van Sprinkles and his boss. Boss: Ah, that will do well enough Van Sprinkles: But I thought the company was called Best Frostlingval Company or something. Are you sure this works? Boss: Yes yes yes! It's perfect! And stop sending screenshots of your full screen. You may end up leaking stuff
category: web
triggers: [frosteau busy with vim thm advent of cyber 23 side quest 3 d, general, 2023 thm aoc side quests, frosteau, busy, vim, thm, advent, cyber, side]
tools: [nmap, file, docker]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: joannebiltz-ctf-writeups-0d5a0ae6c798
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Frosteau Busy With Vim (THM Advent of Cyber '23 Side Quest 3 Difficulty: Insane)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-0d5a0ae6c798.json` (`TECH-563311DE62DEE779`)
**Source validation:** `imported`

## When to use

- Frosteau Busy With Vim (THM Advent of Cyber '23 Side Quest 3 Difficulty: Insane)
- general
- 2023 THM AOC Side Quests

## Steps

### 1. Finding the QR Code

To find the QR code that leads to this challenge you need to complete the task in Day 11 (Active Directory Jingle Bells, Shadow Spells) of THM Advent of Cyber '23. 1. While still logged in as Van Sprinkles, look through the files and directories available. Cat the chatlogs to see the message history between Van Sprinkles and his boss. Boss: Ah, that will do well enough Van Sprinkles: But I thought the company was called Best Frostlingval Company or something. Are you sure this works? Boss: Yes y Documented artifact: 2. In the chatlog_files directory you will find the images from the above chat, including the cropped screenshot. 3. Download the screenshots and note the sizes. You will need to resize the cropped image back to it's original size to see the QR code. 4. I used [Acropalypse-Multi-Tool](https://github.com/frankthetank-music/Acropalypse-Multi-Tool) to resize the cropped image. 5. Scan the QR code and you are in! Welcome to [Frosteau Busy With Vim](https://tryhackme.com/room/bu

**Expected:** At this point I decided to try a reverse shell using metasploit in order to get a prompt outside of vim.

### 2. Finding the QR Code (command 2)

To find the QR code that leads to this challenge you need to complete the task in Day 11 (Active Directory Jingle Bells, Shadow Spells) of THM Advent of Cyber '23. 1. While still logged in as Van Sprinkles, look through the files and directories available. Cat the chatlogs to see the message history between Van Sprinkles and his boss. Boss: Ah, that will do well enough Van Sprinkles: But I thought the company was called Best Frostlingval Company or something. Are you sure this works? Boss: Yes y Documented artifact: We have several ports to check out. Let's start with the most obvious and go to port 80 in a browser. No web service set up. Not enough info to get into SSH on 22. telnet on 8065 kicks you right out. ftp on 8075 has anonymous login - a good target telnet on 8085 opens directly into vim - another good target telnet on 8095 opens directly in nano - and yet another good target Let's start with ftp. Logging in as anonymous takes you into an unknown directory that contains flags

**Expected:** At this point I decided to try a reverse shell using metasploit in order to get a prompt outside of vim.

### 3. Finding the QR Code (command 3)

To find the QR code that leads to this challenge you need to complete the task in Day 11 (Active Directory Jingle Bells, Shadow Spells) of THM Advent of Cyber '23. 1. While still logged in as Van Sprinkles, look through the files and directories available. Cat the chatlogs to see the message history between Van Sprinkles and his boss. Boss: Ah, that will do well enough Van Sprinkles: But I thought the company was called Best Frostlingval Company or something. Are you sure this works? Boss: Yes y Documented artifact: You now have a shell. Searching for .txt files gives you the third flag, `/root/flag-3-of-4.txt`. After a LOT more searching I determined that there must be another docker container we have to access. Doing a process search for dockerd shows you another user besides ubuntu with dockerd, root. With this information I was able to find flag 4 and yetikey3.

**Expected:** At this point I decided to try a reverse shell using metasploit in order to get a prompt outside of vim.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

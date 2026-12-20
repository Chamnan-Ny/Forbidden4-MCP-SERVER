# medium com.pdf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F82CAF83A53EF52`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Chatterbox/drx51-chatterbox.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Chatterbox/drx51-chatterbox.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Hi everyone, I’m come back for the hackthebox writing moment ;) I was waiting for the retired machine ;) Today we are talking about the machine calls chatterbox . It’s a machine to chat with people. There is a chat software on the machine of the challenge. My panel of the own machine Without any delay, let’s go to the goal ;)

## Concept

Hi everyone, I’m come back for the hackthebox writing moment ;) I was waiting for the retired machine ;) Today we are talking about the machine calls chatterbox . It’s a machine to chat with people. There is a chat software on the machine of the challenge. My panel of the own machine Without any delay, let’s go to the goal ;)

## Objective

Reproduce the documented solution for medium com.pdf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ChatterBox WriteUP
- Exploitation
- Post exploitation

## Tools

nmap, netcat, python, dig

## Phases

### analysis: ChatterBox WriteUP

Hi everyone, I’m come back for the hackthebox writing moment ;) I was waiting for the retired machine ;) Today we are talking about the machine calls chatterbox . It’s a machine to chat with people. There is a chat software on the machine of the challenge. My panel of the own machine Without any delay, let’s go to the goal ;)

### exploitation: Exploitation

After reading in deep we can see that the shellcode is customise by the hacker and what he wanna do. what he wanna do. So, we are going to change the shellcode with a reverse shell and feel the IP target with the remote port. So, let’s do it. The exploit BOF The exploit BOF next My ShellCode I’ve used the shellcode above to get a reverse shell. Ok, let’s configure our handler on Metasploit . It’s also possible with Netcat. Enter the payload that I put on the exploit.py “ windows/shell_reverse_tc

### exploitation: Post exploitation

This is the last step in this challenge. At first let’s catch the user flag. The remote target Some tricky command on Windows to see the OS with patch ;) The user’s desktop Investigation on the Alfred user User flag Ok, we’ve got now the user flag. Let’s dig to find the ultime flag, the administrator flag. Root flag location Let’s try catch it ! Try At this step we can’t catch it ! OMG ;) Let’s bypass Root catched To bypass the rights, I used cacls command and changed the right to get the flag.

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Chatterbox/drx51-chatterbox.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Chatterbox/drx51-chatterbox.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

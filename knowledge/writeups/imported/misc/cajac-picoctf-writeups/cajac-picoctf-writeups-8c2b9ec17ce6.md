# Specialer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1BBDFD85558CF375`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/General_Skills/Specialer.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/General_Skills/Specialer.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/378

## Concept

Challenge link: https://learn.cylabacademy.org/library/378

## Objective

Reproduce the documented solution for Specialer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Connect to the server
- Get a list of available commands
- Try to launch a real shell

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/378

**Expected:** Level: Medium
Points: 400
Tags: picoCTF 2023, General Skills, bash, ssh
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES, ET AL.

Description:
Reception of Special has been cool to say the least. That's why we made an exclusive version 
of Special, called Secure Comprehensive Interface for Affecting Linux Empirically Rad, 
or just 'Specialer'. 

With Specialer, we really tried to remove the distractions from using a shell. 
Yes, we took out spell checker because of everybody's complaining. 

But we think you will be excited about our new, reduced feature set for keeping you focused 
on what needs it the most. Please start an instance to test your very own copy of Specialer.

ssh -p 62169 ctf-player@saturn.picoctf.net. The password is d137d16e
 
Hints:
1. What programs do you have access to?

### analysis: Connect to the server

Start by connecting to the server with SSH

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/General_Skills/Specialer]
└─$ ssh -p 62169 ctf-player@saturn.picoctf.net
The authenticity of host '[saturn.picoctf.net]:62169 ([{target_ip}]:62169)' can't be established.
ED25519 key fingerprint is SHA256:lMXKIC17ONzyUJx7ZYBY5VSwoxCz20uq5/Nm+IhXKew.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[saturn.picoctf.net]:62169' (ED25519) to the list of known hosts.
ctf-player@saturn.picoctf.net's password:
<REDACTED_SECRET>
```

### analysis: Get a list of available commands

We can use command-line completion to find out what commmands are available by pressing TAB twice No grep so we can't use the trick we used in the previous challange. And no cat or ls. But there is bash.

```bash
Specialer$
!          ]]         break      command    coproc     done       esac       false      function   if         local      pushd      return     source     times      ulimit     wait
./         alias      builtin    compgen    declare    echo       eval       fc         getopts    in         logout     pwd        select     suspend    trap       umask      while
:          bash       caller     complete   dirs       elif       exec       fg         hash       jobs       mapfile    read       set        test       true       unalias    {
[          bg         case       compopt    disown     else       exit       fi         help       kill       popd       readarray  shift      then       type       unset      }
[[         bind       cd         continue   do         enable     export     for        history    let        printf     readonly   shopt      time       typeset    until
```

### exploitation: Try to launch a real shell

Let's try to launch bash It worked but it was also limited so I logged out of that session.

```bash
Specialer$ bash
Specialer$
!          ]]         break      command    coproc     done       esac       false      function   if         local      pushd      return     source     times      ulimit     wait
./         alias      builtin    compgen    declare    echo       eval       fc         getopts    in         logout     pwd        select     suspend    trap       umask      while
:          bash       caller     complete   dirs       elif       exec       fg         hash       jobs       mapfile    read       set        test       true       unalias    {
[          bg         case       compopt    disown     else       exit       fi         help       kill       popd       readarray  shift      then       type       unset      }
[[         bind       cd         continue   do         enable     export     for        history    let        printf     readonly   shopt      time       typeset    until
Specialer$ exit
exit
Specialer$
```

### analysis: Map out files and directories

Next, I mapped out files and directories with any command (pushd used below) by pressing TAB twice as before

```bash
Specialer$ pushd
.bash_history  .hushlogin     .profile       abra/          ala/           sim/
Specialer$ pushd abra/cada
cadabra.txt   cadaniel.txt
Specialer$ pushd ala/
kazam.txt  mode.txt
Specialer$ pushd sim/
city.txt     salabim.txt
```

### flag_recovery: Get the flag

Since echo is available to us we can use command substitution and input redirection to read files And there we have the flag. For additional information, please see the references below.

```bash
Specialer$ echo $(}
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/General_Skills/Specialer.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/General_Skills/Specialer.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

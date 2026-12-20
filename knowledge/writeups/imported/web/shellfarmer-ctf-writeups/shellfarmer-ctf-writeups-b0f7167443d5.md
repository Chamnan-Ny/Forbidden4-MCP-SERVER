# shell plugin

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4DACD21C05307F9C`
> Repository: shellfarmer/ctf-writeups
> Original path: tamuctf2018/shell-plugin/solution.md
> Source: https://github.com/shellfarmer/ctf-writeups/blob/935386f059a37b853669793cc52f68ffcbe3fe97/tamuctf2018/shell-plugin/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** Tamuctf 2018
**Difficulty:** 

## Description

I'm running a CTF competition that is geared towards newer students. I know that most of the students don't have easy access to a linux machine so why not give students shell access to my server so that they can use it to solve challenges? In order to make this a reality I wrote this cool plugin for CTFd to automatically create an account when they register for the competition. One of the students claims that they can get a root shell on my server though. Can you figure out what happened and fix the issue for me? Code suffers from command injection. Added a fuction to escape quotes and modified the add-user and change-user-pass system calls. Changes:

## Concept

I'm running a CTF competition that is geared towards newer students. I know that most of the students don't have easy access to a linux machine so why not give students shell access to my server so that they can use it to solve challenges? In order to make this a reality I wrote this cool plugin for CTFd to automatically create an account when they register for the competition. One of the students claims that they can get a root shell on my server though. Can you figure out what happened and fix the issue for me? Code suffers from command injection. Added a fuction to escape quotes and modified the add-user and change-user-pass system calls. Changes:

## Objective

Reproduce the documented solution for shell plugin and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- shell-plugin
- shell-plugin (command 2)

## Phases

### exploitation: shell-plugin

I'm running a CTF competition that is geared towards newer students. I know that most of the students don't have easy access to a linux machine so why not give students shell access to my server so that they can use it to solve challenges? In order to make this a reality I wrote this cool plugin for CTFd to automatically create an account when they register for the competition. One of the students claims that they can get a root shell on my server though. Can you figure out what happened and fix

Documented artifact:
16 +  def shellquote(s):
17 +    return "'" + s.replace("'", "'\\''") + "'"
18 +
17 -  os.system("./add-user.sh " + name + " " + password)
20 +  os.system("./add-user.sh " + shellquote(name) + " " + shellquote(password))
20 -  os.system("./change-user-pass.sh " + name + " " + password)
23 +  os.system("./change-user-pass.sh " + shellquote(name) + " " + shellquote(password))

### exploitation: shell-plugin (command 2)

I'm running a CTF competition that is geared towards newer students. I know that most of the students don't have easy access to a linux machine so why not give students shell access to my server so that they can use it to solve challenges? In order to make this a reality I wrote this cool plugin for CTFd to automatically create an account when they register for the competition. One of the students claims that they can get a root shell on my server though. Can you figure out what happened and fix

Documented artifact:
Service Check Succeeded After Attack
flag: <REDACTED_FLAG>

## Source

- Repository: `shellfarmer/ctf-writeups`
- Path: `tamuctf2018/shell-plugin/solution.md`
- Commit: `935386f059a37b853669793cc52f68ffcbe3fe97`
- URL: https://github.com/shellfarmer/ctf-writeups/blob/935386f059a37b853669793cc52f68ffcbe3fe97/tamuctf2018/shell-plugin/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

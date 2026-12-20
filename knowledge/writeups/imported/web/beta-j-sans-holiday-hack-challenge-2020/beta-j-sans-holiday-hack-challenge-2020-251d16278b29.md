# CHALLENGE 1 - Linux Primer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FCA851E5BF1F7AE2`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2020
> Original path: CHALLENGES.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2020/blob/852cc6862fa2ff05ca75b8c80d0c1854915eb7a1/CHALLENGES.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** SANS Holiday Hack Challenge 2020
**Difficulty:** 

## Description

1. Perform a directory listing of your home directory to find a munchkin and retrieve a lollipop! 2. Now find the munchkin inside the munchkin. 3. Great, now remove the munchkin in your home directory. 4. Print the present working directory using a command. 5. Good job but it looks like another munchkin hid itself in you home directory. Find the hidden munchkin! 6. Excellent, now find the munchkin in your command history. 7. Find the munchkin in your environment variables. 8. Next, head into the workshop. 9. A munchkin is hiding in one of the workshop toolboxes. Use "grep" while ignoring case to find which toolbox the munchkin is in. 10. A munchkin is blocking the lollipop_engine from starti

## Concept

1. Perform a directory listing of your home directory to find a munchkin and retrieve a lollipop! 2. Now find the munchkin inside the munchkin. 3. Great, now remove the munchkin in your home directory. 4. Print the present working directory using a command. 5. Good job but it looks like another munchkin hid itself in you home directory. Find the hidden munchkin! 6. Excellent, now find the munchkin in your command history. 7. Find the munchkin in your environment variables. 8. Next, head into the workshop. 9. A munchkin is hiding in one of the workshop toolboxes. Use "grep" while ignoring case to find which toolbox the munchkin is in. 10. A munchkin is blocking the lollipop_engine from starti

## Objective

Reproduce the documented solution for CHALLENGE 1 - Linux Primer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- PROCEDURE : (command 3)
- Level 7:

## Tools

curl, python, strings, file, cyberchef

## Phases

### analysis: PROCEDURE :

1. Perform a directory listing of your home directory to find a munchkin and retrieve a lollipop! 2. Now find the munchkin inside the munchkin. 3. Great, now remove the munchkin in your home directory. 4. Print the present working directory using a command. 5. Good job but it looks like another munchkin hid itself in you home directory. Find the hidden munchkin! 6. Excellent, now find the munchkin in your command history. 7. Find the munchkin in your environment variables. 8. Next, head into the

```bash
ls
```

**Expected:** $ pwd
...
$ history
...
$ env
...
$ ln -s fuse0 fuse1
...
$ ps –e
...
$ netstat –napt
...
$ kill 28786
...
$ exit

### analysis: PROCEDURE : (command 2)

1. Perform a directory listing of your home directory to find a munchkin and retrieve a lollipop! 2. Now find the munchkin inside the munchkin. 3. Great, now remove the munchkin in your home directory. 4. Print the present working directory using a command. 5. Good job but it looks like another munchkin hid itself in you home directory. Find the hidden munchkin! 6. Excellent, now find the munchkin in your command history. 7. Find the munchkin in your environment variables. 8. Next, head into the

```bash
cat munchkin_19315479765589239
```

**Expected:** $ pwd
...
$ history
...
$ env
...
$ ln -s fuse0 fuse1
...
$ ps –e
...
$ netstat –napt
...
$ kill 28786
...
$ exit

### analysis: PROCEDURE : (command 3)

1. Perform a directory listing of your home directory to find a munchkin and retrieve a lollipop! 2. Now find the munchkin inside the munchkin. 3. Great, now remove the munchkin in your home directory. 4. Print the present working directory using a command. 5. Good job but it looks like another munchkin hid itself in you home directory. Find the hidden munchkin! 6. Excellent, now find the munchkin in your command history. 7. Find the munchkin in your environment variables. 8. Next, head into the

```bash
rm munchkin_19315479765589239
```

**Expected:** $ pwd
...
$ history
...
$ env
...
$ ln -s fuse0 fuse1
...
$ ps –e
...
$ netstat –napt
...
$ kill 28786
...
$ exit

### analysis: Level 7:

Yeah.,..this is about as far as my coding skills can get me :/

Documented artifact:
for (x = 1; x < 9; x += 4) {
  elf.moveDown(x)
  lever(x - 1)
  elf.moveLeft(x + 1)
  lever(x)
  elf.moveUp(x + 2)
  lever(x + 1)
  elf.moveRight(x + 3)
  lever(x + 2)
}
elf.moveUp(2)
elf.moveLeft(4)
elf.tell_munch(cleansum)
function lever(num) {
  elf.pull_lever(num)
}
function cleansum(arg) {
  var filtered = arg.filter(Number)
  for (var i = 0; i < filtered.length; i++) {
    total += filtered[i]
  }
  return total
}

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2020`
- Path: `CHALLENGES.md`
- Commit: `852cc6862fa2ff05ca75b8c80d0c1854915eb7a1`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2020/blob/852cc6862fa2ff05ca75b8c80d0c1854915eb7a1/CHALLENGES.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

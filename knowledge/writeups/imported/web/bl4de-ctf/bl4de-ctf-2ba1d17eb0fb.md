# Hack.lu CTF 2015 - Module Loader (Web, 100pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9E05CCCB1A1E07DF`
> Repository: bl4de/ctf
> Original path: 2015/HACK.LU_CTF_2015/Module_Loader_Web100_writeup.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2015/HACK.LU_CTF_2015/Module_Loader_Web100_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** 2015
**Difficulty:** 

## Description

100 Points by lucebac (Web) Since his students never know what date it is and how much time they have until the next homework's deadline, Mr P. H. Porter wrote a little webapp for that.

## Concept

100 Points by lucebac (Web) Since his students never know what date it is and how much time they have until the next homework's deadline, Mr P. H. Porter wrote a little webapp for that.

## Objective

Reproduce the documented solution for Hack.lu CTF 2015 - Module Loader (Web, 100pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file

## Phases

### exploitation: Solution

We get simple web application with two available options: After quick research there's an obvious LFI (Local File Include) We can include any file using url: And here's source code of _timer_ module - it's just printed out, PHP code is not executed here: Also, we can display _.htaccess_, which contains some directory with quite "obvious" name :P Let's take a look there and here we go: Last thing is to use LFI and see, what's in flag.php file: school.fluxfingers.net:1522/?module=../3cdcf3c63dc02f

Documented artifact:
school.fluxfingers.net:1522/?module=../modules/timer

### exploitation: Solution (command 2)

We get simple web application with two available options: After quick research there's an obvious LFI (Local File Include) We can include any file using url: And here's source code of _timer_ module - it's just printed out, PHP code is not executed here: Also, we can display _.htaccess_, which contains some directory with quite "obvious" name :P Let's take a look there and here we go: Last thing is to use LFI and see, what's in flag.php file: school.fluxfingers.net:1522/?module=../3cdcf3c63dc02f

```php
-->

var clock = document.getElementById("clock");
var now = new Date();
clock.innerHTML = countdown(new Date(, , )).toString();
setInterval(function(){clock.innerHTML = countdown(new Date(, , )).toString();}, 1000);
```

### exploitation: Solution (command 3)

We get simple web application with two available options: After quick research there's an obvious LFI (Local File Include) We can include any file using url: And here's source code of _timer_ module - it's just printed out, PHP code is not executed here: Also, we can display _.htaccess_, which contains some directory with quite "obvious" name :P Let's take a look there and here we go: Last thing is to use LFI and see, what's in flag.php file: school.fluxfingers.net:1522/?module=../3cdcf3c63dc02f

Documented artifact:

#    Options -Indexes
#
# -->

## Source

- Repository: `bl4de/ctf`
- Path: `2015/HACK.LU_CTF_2015/Module_Loader_Web100_writeup.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2015/HACK.LU_CTF_2015/Module_Loader_Web100_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

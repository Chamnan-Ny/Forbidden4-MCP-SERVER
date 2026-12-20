# what-you-see-is-what-you-git

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FDD14FDCB8FDAD91`
> Repository: siunam321/CTF-Writeups
> Original path: BuckeyeCTF-2022/Misc/what-you-see-is-what-you-git/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Misc/what-you-see-is-what-you-git/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** BuckeyeCTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆ I definitely made a Git repo, but I somehow broke it. Something about not getting a HEAD of myself. Author: matthewa26 Difficulty: Beginner

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆ I definitely made a Git repo, but I somehow broke it. Something about not getting a HEAD of myself. Author: matthewa26 Difficulty: Beginner

## Objective

Reproduce the documented solution for what-you-see-is-what-you-git and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

file, git

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a git repository! Let's check any logs there! Hmm... Nothing? However in the logs/HEAD, there are some commits! Hmm... Looks like the refs/heads/main is missing. Normal git repositroy: Since I have a normal git repository, let's compare both of them. In my normal git repository, the refs/heads/main is a hex value, which is the latest commit hash: However, the challenge's git is missing the latest commit hash! Let's create a new main file before the

Documented artifact:
┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/what-you-see-is-what-you-git]
└─# unzip what-you-see-is-what-you-git.zip 
Archive:  what-you-see-is-what-you-git.zip
   creating: what-u-see-is-what-u-git/
  inflating: what-u-see-is-what-u-git/flag  
   creating: what-u-see-is-what-u-git/.git/
  inflating: what-u-see-is-what-u-git/.git/config  
   creating: what-u-see-is-what-u-git/.git/objects/
  inflating: what-u-see-is-what-u-git/.git/HEAD  
   creating: what-u-see-is-what-u-git/.git/info/
   creating: what-u-see-is-what-u-git/.git/logs/
  inflating: what-u-see-is-what-u-git/.git/description  
   creating: what-u-see-is-what-u-git/.git/hooks/
   creating: what-u-see-is-what-u-git/.git/refs/
  inflating: what-u-see-is-what-u-git/.git/index  
  inflating: what-u-see-is-what-u-git/.git/COMMIT_EDITMSG  
   creating: what-u-see-is-what-u-git/.git/objects/02/
   creating: what-u-see-is-what-u-git/.git/objects/a4/
   creating: what-u-see-is-what-u-git/.git/objects/bb/

**Expected:** ┌──(root🌸siunam)-[~/…/BuckeyeCTF-2022/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git]
└─# git log
fatal: your current branch 'main' does not have any commits yet
...
┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git]
└─# cat HEAD                   
ref: refs/heads/main
                                                                                                           
┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git]
└─# ls -lah refs/heads/ 
total 8.0K
drwxr-xr-x 2 root root 4.0K Nov  5 23:30 .
drwxr-xr-x 4 root root 4.0K Nov  4 20:12 ..
...
┌──(root🌸siunam)-[~/gitrepo/CTF-Writeups/.git]
└─# ls refs/heads/             
total 12K
drwxr-xr-x 2 root root 4.0K Nov  3 06:26 .
drwxr-xr-x 5 root root 4.0K Oct 31 05:03 ..
-rw-r--r-- 1 root root   41 Nov  3 06:26 main
...
┌──(root🌸siunam)-[~/gitrepo/CTF-Writeups/.git]
└─# cat refs/heads/main         
6afd7e3096c026105c7c332ec6f9ef3ad5fab73f
                                                                                                           
┌──(root🌸siunam)-[~/gitrepo/CTF-Writeups/.git]
└─# cat logs/HEAD      
0000000000000000000000000000000000

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's a git repository! Let's check any logs there! Hmm... Nothing? However in the logs/HEAD, there are some commits! Hmm... Looks like the refs/heads/main is missing. Normal git repositroy: Since I have a normal git repository, let's compare both of them. In my normal git repository, the refs/heads/main is a hex value, which is the latest commit hash: However, the challenge's git is missing the latest commit hash! Let's create a new main file before the

Documented artifact:
┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git]
└─# cat logs/HEAD 
0000000000000000000000000000000000000000 30b26c2c7e8d48612cc5f6da4a374e262ccf860c NOT Gent Semaj   1667608995 -0400	commit (initial): Initial commit
30b26c2c7e8d48612cc5f6da4a374e262ccf860c 02417f390d6d72ad68082cd243760461aa3bd42a Shannon's Man  1667609597 -0400	commit: Added Andy Warhol effect to file

7ae8453a76a41d40bdfcc7992175390f70ba9fdf c4681c8d561653cee9ecbea5d5ca5629adfd67a4 Matthew Ayers  1667704926 -0400	commit: Hid the flag

**Expected:** ┌──(root🌸siunam)-[~/…/BuckeyeCTF-2022/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git]
└─# git log
fatal: your current branch 'main' does not have any commits yet
...
┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git]
└─# cat HEAD                   
ref: refs/heads/main
                                                                                                           
┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git]
└─# ls -lah refs/heads/ 
total 8.0K
drwxr-xr-x 2 root root 4.0K Nov  5 23:30 .
drwxr-xr-x 4 root root 4.0K Nov  4 20:12 ..
...
┌──(root🌸siunam)-[~/gitrepo/CTF-Writeups/.git]
└─# ls refs/heads/             
total 12K
drwxr-xr-x 2 root root 4.0K Nov  3 06:26 .
drwxr-xr-x 5 root root 4.0K Oct 31 05:03 ..
-rw-r--r-- 1 root root   41 Nov  3 06:26 main
...
┌──(root🌸siunam)-[~/gitrepo/CTF-Writeups/.git]
└─# cat refs/heads/main         
6afd7e3096c026105c7c332ec6f9ef3ad5fab73f
                                                                                                           
┌──(root🌸siunam)-[~/gitrepo/CTF-Writeups/.git]
└─# cat logs/HEAD      
0000000000000000000000000000000000

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file: It's a git repository! Let's check any logs there! Hmm... Nothing? However in the logs/HEAD, there are some commits! Hmm... Looks like the refs/heads/main is missing. Normal git repositroy: Since I have a normal git repository, let's compare both of them. In my normal git repository, the refs/heads/main is a hex value, which is the latest commit hash: However, the challenge's git is missing the latest commit hash! Let's create a new main file before the

Documented artifact:
┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git]
└─# cat logs/HEAD 
0000000000000000000000000000000000000000 30b26c2c7e8d48612cc5f6da4a374e262ccf860c NOT Gent Semaj   1667608995 -0400	commit (initial): Initial commit
30b26c2c7e8d48612cc5f6da4a374e262ccf860c 02417f390d6d72ad68082cd243760461aa3bd42a Shannon's Man  1667609597 -0400	commit: Added Andy Warhol effect to file

7ae8453a76a41d40bdfcc7992175390f70ba9fdf c4681c8d561653cee9ecbea5d5ca5629adfd67a4 Matthew Ayers  1667704926 -0400	commit: Hid the flag

**Expected:** ┌──(root🌸siunam)-[~/…/BuckeyeCTF-2022/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git]
└─# git log
fatal: your current branch 'main' does not have any commits yet
...
┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git]
└─# cat HEAD                   
ref: refs/heads/main
                                                                                                           
┌──(root🌸siunam)-[~/…/Misc/what-you-see-is-what-you-git/what-u-see-is-what-u-git/.git]
└─# ls -lah refs/heads/ 
total 8.0K
drwxr-xr-x 2 root root 4.0K Nov  5 23:30 .
drwxr-xr-x 4 root root 4.0K Nov  4 20:12 ..
...
┌──(root🌸siunam)-[~/gitrepo/CTF-Writeups/.git]
└─# ls refs/heads/             
total 12K
drwxr-xr-x 2 root root 4.0K Nov  3 06:26 .
drwxr-xr-x 5 root root 4.0K Oct 31 05:03 ..
-rw-r--r-- 1 root root   41 Nov  3 06:26 main
...
┌──(root🌸siunam)-[~/gitrepo/CTF-Writeups/.git]
└─# cat refs/heads/main         
6afd7e3096c026105c7c332ec6f9ef3ad5fab73f
                                                                                                           
┌──(root🌸siunam)-[~/gitrepo/CTF-Writeups/.git]
└─# cat logs/HEAD      
0000000000000000000000000000000000

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `BuckeyeCTF-2022/Misc/what-you-see-is-what-you-git/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Misc/what-you-see-is-what-you-git/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

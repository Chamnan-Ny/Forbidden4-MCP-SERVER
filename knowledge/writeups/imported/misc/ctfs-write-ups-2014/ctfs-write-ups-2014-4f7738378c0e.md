# Stripe CTF3: level1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8738FE082FD7F17B`
> Repository: ctfs/write-ups-2014
> Original path: stripe-ctf3/level1/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/stripe-ctf3/level1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Stripe CTF 3
**Difficulty:** 

## Description

Cryptocurrencies are all the rage these days. Thus, today we’re proud to announce the release of a new one, entitled Gitcoin. It’s easy to start a new Gitcoin instance: you start with a Git repository containing a LEDGER.txt file, which represents the starting balances (denoted in the form username: ). You then transact by committing balance updates to the repository. A valid ledger might look like this: There’s a twist, however: in order to push a new commit, that commit’s SHA1 must be lexicographically less than the value contained in the repository’s difficulty.txt file. For instance, a commit in a Gitcoin blockchain with difficulty 00005 might look something like the following: However, it wouldn’t be valid if difficulty.txt contained 00003 or 000001. The Git repository’s history thus forms a blockchain with a proof-of-work for each block, just like in Bitcoin. Of > course, unlike Bi

## Concept

Cryptocurrencies are all the rage these days. Thus, today we’re proud to announce the release of a new one, entitled Gitcoin. It’s easy to start a new Gitcoin instance: you start with a Git repository containing a LEDGER.txt file, which represents the starting balances (denoted in the form username: ). You then transact by committing balance updates to the repository. A valid ledger might look like this: There’s a twist, however: in order to push a new commit, that commit’s SHA1 must be lexicographically less than the value contained in the repository’s difficulty.txt file. For instance, a commit in a Gitcoin blockchain with difficulty 00005 might look something like the following: However, it wouldn’t be valid if difficulty.txt contained 00003 or 000001. The Git repository’s history thus forms a blockchain with a proof-of-work for each block, just like in Bitcoin. Of > course, unlike Bi

## Objective

Reproduce the documented solution for Stripe CTF3: level1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, gdb, file, git

## Phases

### analysis: Write-up

The bottleneck in the provided miner script is the following code, found within a hot loop: This code generates a Git commit object and computes its hash. Because a new git process is launched for every commit object we want to check, this is pretty slow. The key to solving this challenge is to re-implement Git’s object hashing ourselves. I ended up rewriting the entire miner script in Python — see miner.py. Use it as follows:

```bash
body="tree $tree
parent $parent
author CTF user  $timestamp +0000
committer CTF user  $timestamp +0000

Give me a Gitcoin

$counter"

# See http://git-scm.com/book/en/Git-Internals-Git-Objects for
# details on Git objects.
sha1=$(git hash-object -t commit --stdin <<< "$body")
```

### analysis: Write-up (command 2)

The bottleneck in the provided miner script is the following code, found within a hot loop: This code generates a Git commit object and computes its hash. Because a new git process is launched for every commit object we want to check, this is pretty slow. The key to solving this challenge is to re-implement Git’s object hashing ourselves. I ended up rewriting the entire miner script in Python — see miner.py. Use it as follows:

```bash
./miner.py lvl1-qfrfxagh@stripe-ctf.com:level1 user-hpbsuozt
Mining…
Mined a Gitcoin! The SHA-1 is:
00000037948a0bc8e05e3f85c3198636362c9f40
HEAD is now at 00000037 Give me a Gitcoin
To lvl1-qfrfxagh@stripe-ctf.com:level1
 ! [rejected]        master -> master (fetch first)
error: failed to push some refs to 'lvl1-qfrfxagh@stripe-ctf.com:level1'
hint: Updates were rejected because the remote contains work that you do
hint: not have locally. This is usually caused by another repository pushing
hint: to the same ref. You may want to first integrate the remote changes
hint: (e.g., 'git pull ...') before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
Starting over :(
Mining…
Mined a Gitcoin! The SHA-1 is:
00000068d3ff02e5a12967049697ab532ef2b19b
HEAD is now at 00000068 Give me a Gitcoin
Counting objects: 5, done.
Delta compression using up to 8 threads.
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 398 bytes | 0 bytes/s, done.
Total 3 (delta 1), reused 0 (delta 0)
remote: ===================
remote:
remote: Congratulations, user-hpbsuozt! You've just earned your first Gitcoin. Your leaderboard score is 50.
remote:
remote:
remote: The bots will stop now. You can run `git clone lvl1-qfrfxagh@stripe-ctf.com:current-round` to go head-to-head against other Gitcoin miners and earn more points.
remote:
remote: ===================
To lvl1-qfrfxagh@stripe-ctf.com:level1
   000000ae..00000068 master -> master
Success :)
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `stripe-ctf3/level1/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/stripe-ctf3/level1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

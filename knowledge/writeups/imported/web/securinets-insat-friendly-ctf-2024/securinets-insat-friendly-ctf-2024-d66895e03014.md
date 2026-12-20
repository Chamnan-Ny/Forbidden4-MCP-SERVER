# HashKitty Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-97EAC6C346DCA5B9`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Web/hashkitty/solver/Instructions.md
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Web/hashkitty/solver/Instructions.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

Upon opening the task, we notice that there's a hardcoded hash for the admin password, which is a really REALLY bad thing to do. Hardcoded means that the password hash is in the app code itself and not in a database, for example. After studying a little bit about what hashes are and further reading the code to see that the username is admin and that the hashing algorithm is SHA-256, we can form some hypotheses about what we can do. Since hashes are not directly reversible, we can only (for now) use the same hashing algorithm on a bunch of popular passwords and see if it's the same hash. Thankfully, we have a tool for that, and it's called Hashcat, hence the name Hashkitty.

## Concept

Upon opening the task, we notice that there's a hardcoded hash for the admin password, which is a really REALLY bad thing to do. Hardcoded means that the password hash is in the app code itself and not in a database, for example. After studying a little bit about what hashes are and further reading the code to see that the username is admin and that the hashing algorithm is SHA-256, we can form some hypotheses about what we can do. Since hashes are not directly reversible, we can only (for now) use the same hashing algorithm on a bunch of popular passwords and see if it's the same hash. Thankfully, we have a tool for that, and it's called Hashcat, hence the name Hashkitty.

## Objective

Reproduce the documented solution for HashKitty Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2: Preparing to Crack the Hash
- Step 4: Running Hashcat
- Step 5: Analyzing the Results
- Step 6: Logging In

## Tools

file, hashcat

## Phases

### analysis: **Step 2: Preparing to Crack the Hash**

First, we need to save the hash into a file. Create a file called hash.txt and add the hardcoded hash from the code:

**Expected:** b31f2c047e442f9e88f27ab3742c18d8a305d43ac034c6b0f65fb095260c5a7a

### analysis: **Step 4: Running Hashcat**

Now that we have our hash and wordlist, let's run Hashcat. Open your terminal and execute the following command: Explanation: m 1400: Specifies the hash type (1400 corresponds to SHA-256). hash.txt: The file containing our target hash. /path/to/wordlist/rockyou.txt: The path to your wordlist. show: shows the output in the CLI

```bash
hashcat -m 1400 hash.txt /path/to/wordlist/rockyou.txt --show
```

### analysis: **Step 5: Analyzing the Results**

Hashcat will attempt to match the hash in hash.txt against hashes of words in rockyou.txt using SHA-256. If successful, it will output the cracked password in the terminal. After a while, Hashcat should output: This means that the password corresponding to the SHA-256 hash is not2secure.

**Expected:** b31f2c047e442f9e88f27ab3742c18d8a305d43ac034c6b0f65fb095260c5a7a:not2secure

### analysis: **Step 6: Logging In**

Now, return to the challenge page, enter the credentials: Username: admin Password: <REDACTED_SECRET> And voilà! You should be logged in, revealing the flag:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Web/hashkitty/solver/Instructions.md`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Web/hashkitty/solver/Instructions.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# ALTERNATE SOLUTION

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5503241B00E28ACA`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Web/hashkitty2/solver/Instructions.md
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Web/hashkitty2/solver/Instructions.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

When inspecting the code, we notice some changes in how the password is processed. Here's what we found: A new variable called seasoning was added with the value "03". The seasoning value is added to the password before it's turned into a hash and checked against the stored hash.

## Concept

When inspecting the code, we notice some changes in how the password is processed. Here's what we found: A new variable called seasoning was added with the value "03". The seasoning value is added to the password before it's turned into a hash and checked against the stored hash.

## Objective

Reproduce the documented solution for ALTERNATE SOLUTION and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Cracking the Hash with Hashcat
- Example Output
- Pro Tip

## Tools

file, hashcat

## Phases

### analysis: Cracking the Hash with Hashcat

Hashcat is a tool specifically designed for cracking hashes, especially when there’s more complexity involved, like a salt. After reading through its documentation, we found out how to use Hashcat when you know both the hash and the salt. Here’s the command: Breaking it down: m 1410: This tells Hashcat that the hash format is SHA-256 with a salt. The number 1410 is the specific code for that type of hash. a 0: This sets the attack mode to "straight," meaning Hashcat will try each word from a wor

```bash
hashcat -m 1410 -a 0 hash.txt /usr/share/wordlists/rockyou.txt
```

### analysis: Example Output

After running the command, Hashcat will work its magic and if the password is in the wordlist, you'll see something like this in the output: In this case, h@ppybirthday is the correct password! The value 03 is the salt, but you don’t need to add it when entering the password, because the code handles that for you.

```bash
c4a521f815496be53f64ef8e1e3f2ab964dbcf5d94cb21cc965796a44985ebb4:03:h@ppybirthday
```

**Expected:** output: In this case, h@ppybirthday is the correct password! The value 03 is the salt, but you don’t need to add it when entering the password, because the code handles that for you.

### analysis: Pro Tip

If you've run the command once and want to check the result later without re-cracking it, you can use the --show option in Hashcat to see the cracked password again:

```bash
hashcat -m 1410 --show hash.txt
```

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Web/hashkitty2/solver/Instructions.md`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Web/hashkitty2/solver/Instructions.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Corridor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0B127821B61A1615`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/Corridor/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Corridor/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Welcome to my another writeup! In this TryHackMe Corridor room, you'll learn: IDOR vulnerability, or Insecure Direct Object Reference! Without further ado, let's dive in.

## Concept

Welcome to my another writeup! In this TryHackMe Corridor room, you'll learn: IDOR vulnerability, or Insecure Direct Object Reference! Without further ado, let's dive in.

## Objective

Reproduce the documented solution for Corridor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- HTTP on Port 80
- HTTP on Port 80 (command 2)
- HTTP on Port 80 (command 3)

## Tools

curl, python, john

## Phases

### analysis: Background

Can you escape the Corridor? Difficulty: Easy Overall difficulty for me: Very easy

**Expected:** You have found yourself in a strange corridor. Can you find your way back to where you came?  

In this challenge, you will explore potential IDOR vulnerabilities. Examine the URL endpoints you access as you navigate the website and note the hexadecimal values you find (they look an awful lot like a hash, don't they?). This could help you uncover website locations you were not expected to access.

### analysis: HTTP on Port 80

First, let's add a domain to /etc/hosts: (Optional, but it's a good practice to do it.) In the home page, it seems like it's an empty page. But, if you look at the View-Source page (Ctrl + U): View-Source: Those hexadecimal values looks like a hash! (Hash has a fixed length.) Before we crack them, let's clean those up! Next, we can use hash-identifier to identify what is the hash algorithm: It's MD5 hash! Armed with this information, we can crack them via john, or John The Ripper: Hmm? It's all

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor]
└─# export RHOSTS={target_ip}

┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor]
└─# echo '$RHOSTS corridor.thm' | tee -a /etc/hosts

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor]
└─# hash-identifier                            
[...]
 HASH: {Redacted}

Possible Hashs:
[+] MD5
[+] Domain Cached Credentials - MD4(MD4(($pass)).(strtolower($username)))
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor]
└─# john --wordlist=/usr/share/wordlists/rockyou.txt --format=RAW-MD5 cleaned_hash.txt
[...]
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor]
└─# echo -n '0' | md5sum
{Redacted}  -

### analysis: HTTP on Port 80 (command 2)

First, let's add a domain to /etc/hosts: (Optional, but it's a good practice to do it.) In the home page, it seems like it's an empty page. But, if you look at the View-Source page (Ctrl + U): View-Source: Those hexadecimal values looks like a hash! (Hash has a fixed length.) Before we crack them, let's clean those up! Next, we can use hash-identifier to identify what is the hash algorithm: It's MD5 hash! Armed with this information, we can crack them via john, or John The Ripper: Hmm? It's all

Documented artifact:

        
        
        
        
        
        
        <area target="" alt="{Redacted}" title="{Redacted}" href="[{Redacted}](view-source:http://corri

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor]
└─# hash-identifier                            
[...]
 HASH: {Redacted}

Possible Hashs:
[+] MD5
[+] Domain Cached Credentials - MD4(MD4(($pass)).(strtolower($username)))
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor]
└─# john --wordlist=/usr/share/wordlists/rockyou.txt --format=RAW-MD5 cleaned_hash.txt
[...]
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor]
└─# echo -n '0' | md5sum
{Redacted}  -

### analysis: HTTP on Port 80 (command 3)

First, let's add a domain to /etc/hosts: (Optional, but it's a good practice to do it.) In the home page, it seems like it's an empty page. But, if you look at the View-Source page (Ctrl + U): View-Source: Those hexadecimal values looks like a hash! (Hash has a fixed length.) Before we crack them, let's clean those up! Next, we can use hash-identifier to identify what is the hash algorithm: It's MD5 hash! Armed with this information, we can crack them via john, or John The Ripper: Hmm? It's all

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor]
└─# curl http://corridor.thm/ -o hash.txt

┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor]
└─# cat hash.txt | cut -d '"' -f 4 | awk 'length($0) == 32' > cleaned_hash.txt

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor]
└─# hash-identifier                            
[...]
 HASH: {Redacted}

Possible Hashs:
[+] MD5
[+] Domain Cached Credentials - MD4(MD4(($pass)).(strtolower($username)))
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor]
└─# john --wordlist=/usr/share/wordlists/rockyou.txt --format=RAW-MD5 cleaned_hash.txt
[...]
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)     
{Redacted}                (?)
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Corridor]
└─# echo -n '0' | md5sum
{Redacted}  -

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/Corridor/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Corridor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

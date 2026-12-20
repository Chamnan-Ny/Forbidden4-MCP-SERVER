# File path traversal, simple case

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B528200DA964E094`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Directory-Traversal/DT-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Directory-Traversal/DT-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: File path traversal, simple case! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: File path traversal, simple case! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for File path traversal, simple case and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite, file

## Phases

### exploitation: Exploitation

Home page: View-source: As you can see, the img tag's attribute src is using a GET parameter called filename. This might be vulnerable to path traversal! Let's open one of those product images: Hmm... What if I can use the ../ to move up a directory level and try to retrieve /etc/passwd file? To do so, I'll intercept the request via Burp Suite: When we move up 1 directory level, it outputs No such file. Let's move up more directory levels until we retrieved the /etc/passwd file! When we move up

**Expected:** The Lazy Dog
        
        $81.33
        View details
    
    
        
        All-in-One Typewriter
        
        $50.04
        View details
    
    [...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Directory-Traversal/DT-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Directory-Traversal/DT-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

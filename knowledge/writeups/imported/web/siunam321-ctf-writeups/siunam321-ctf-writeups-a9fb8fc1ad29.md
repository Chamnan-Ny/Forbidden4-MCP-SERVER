# logon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8682571782FABE4`
> Repository: siunam321/CTF-Writeups
> Original path: picoGym/Web-Exploitation/logon/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoGym/Web-Exploitation/logon/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this picoGym challenge, you'll learn: Exploiting Broken Access Control (BAC)! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this picoGym challenge, you'll learn: Exploiting Broken Access Control (BAC)! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for logon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration

## Tools

burpsuite

## Phases

### enumeration: Enumeration

Home page: View source page: In here, we see the home page has a login form. When when clicked on the "Sign In" button, it'll send a POST request to /login, with parameter user, password. In the challenge's description, it said: "Can you login as Joe and find what they've been looking at?" Now, we can try to login: Burp Suite HTTP history: When we sent a POST request to /login, it'll redirect us to /flag, and set 3 new cookies: password, username, admin.

**Expected:** [...]

        
            
        
        
            
        
    
    
        
            
        
    

[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoGym/Web-Exploitation/logon/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoGym/Web-Exploitation/logon/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

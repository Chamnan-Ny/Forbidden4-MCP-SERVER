# Burp Suite Intruder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4CBA6783BA79FCE4`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Burp Suite Intruder.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Burp%20Suite%20Intruder.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

In the previous task, we gained access to the support system. Now it's time to see what we can do with it! The home interface shows us a table of tickets -- if we click on any of the rows in the table, we get redirected to a page where we can view the full ticket. Looking at the URL, we can see that these pages are numbered, e.g.: http://{target_ip}/support/ticket/NUMBER So, what does this mean? The numbering means that we know the tickets aren't being identified by hard-to-guess IDs -- they are simply assigned an integer identifier. What happens if we use intruder to fuzz the/support/ticket/NUMBER endpoint? One of two things will happen: The endpoint has been set up correctly only to allow us to view tickets that are assigned to our current user, or The endpoint has not had the correct access controls set, which would allow us to read all of the existing tickets! If this is the case, t

## Concept

In the previous task, we gained access to the support system. Now it's time to see what we can do with it! The home interface shows us a table of tickets -- if we click on any of the rows in the table, we get redirected to a page where we can view the full ticket. Looking at the URL, we can see that these pages are numbered, e.g.: http://{target_ip}/support/ticket/NUMBER So, what does this mean? The numbering means that we know the tickets aren't being identified by hard-to-guess IDs -- they are simply assigned an integer identifier. What happens if we use intruder to fuzz the/support/ticket/NUMBER endpoint? One of two things will happen: The endpoint has been set up correctly only to allow us to view tickets that are assigned to our current user, or The endpoint has not had the correct access controls set, which would allow us to read all of the existing tickets! If this is the case, t

## Objective

Reproduce the documented solution for Burp Suite Intruder and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Example
- CSRF Token Bypass

## Tools

ffuf, burpsuite, wget, file

## Phases

### analysis: Example

We have covered a lot of theory in the last section -- it is now past time that we put it all into practice. Let's try to gain access to the support portal: /support/login. This is a fairly typical login portal. Looking at the source code for the form, we can see that there are no protective measures in place: Support Login Form Source Code This lack of protective measures means that we could very easily attack this form using a cluster bomb attack for a bruteforce. But, there is a much easier o

Documented artifact:

    
        
        Username
    
    
        
        Password
    
    Login!

### exploitation: CSRF Token Bypass

Let's crank this up a notch with an extra mile exercise. This challenge will be a slightly harder variant of the credential stuffing attack that we carried out a few tasks ago -- only this time there will be measures in place to make bruteforcing harder. If you are comfortable using Burp Macros, please feel free to do this challenge blind; otherwise, read on! Let's start by catching a request to http://{target_ip}/admin/login/ and reviewing the response: Example Positions HTTP/1.1 200 OK Server

Documented artifact:

    
        
        Username
    
    
        
        Password
    
    
    Login!

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Burp Suite Intruder.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Burp%20Suite%20Intruder.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

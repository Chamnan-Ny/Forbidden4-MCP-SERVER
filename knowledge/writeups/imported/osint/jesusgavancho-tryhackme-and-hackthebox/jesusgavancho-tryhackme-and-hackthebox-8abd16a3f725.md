# Phishing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-200866108E3490AE`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Phishing.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Phishing.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** Unknown
**Difficulty:** 

## Description

This room will take you through what phishing is, how it's performed, some valuable tools and why it's an essential part of a Red Team engagement. Now it's time to move to the next task and receive your Intro to Phishing!

## Concept

This room will take you through what phishing is, how it's performed, some valuable tools and why it's an essential part of a Red Team engagement. Now it's time to move to the next task and receive your Intro to Phishing!

## Objective

Reproduce the documented solution for Phishing and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writing Convincing Phishing Emails
- Using GoPhish

## Tools

file, dig

## Phases

### analysis: Writing Convincing Phishing Emails

We have three things to work with regarding phishing emails: the sender's email address, the subject and the content. The Senders Address: Ideally, the sender's address would be from a domain name that spoofs a significant brand, a known contact, or a coworker. See the Choosing A Phishing Domain task below for more information on this. To find what brands or people a victim interacts with, you can employ OSINT (Open Source Intelligence) tactics. For example: Observe their social media account fo

Documented artifact:
Click Here

https://onlinebank.thm

### analysis: Using GoPhish

This task will take you through setting up GoPhish, sending a phishing campaign and capturing user credentials from a spoof website. Firstly launch the virtual machine by clicking the green Start Machine button on the right; once loaded, click the following URL to open the GoPhish login page https://10-10-91-87.p.thmlabs.com:8443 (if you receive an Nginx error, wait another 30 seconds and try again). You should be able to log in with the username: admin and password: <REDACTED_SECRET> Sending Profiles:

Documented artifact:

    
    ACME IT SUPPORT - Admin Panel
    
        body { font-family: "Ubuntu", monospace; text-align: center }
        div.login-form { margin:auto; width:300px; border:1px solid #ececec; padding:10px;text-align: left;font-size:13px;}
        div.login-form div input { margin-bottom:7px;}
        div.login-form input { width:280px;}
        div.login-form div:last-child { text-align: center; }
        div.login-form div:last-child input { width:100px;}
    

    ACME IT SUPPORT
    Admin Panel
    
        
            Username:
            
            Password:

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Phishing.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Phishing.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

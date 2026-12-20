# Phishing Emails 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A6980F67262BC2E0`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Phishing Emails 3.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Phishing%20Emails%203.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Remember from Phishing Room 1; we covered how to manually sift through the email raw source code to extract information. In this room, we will look at various tools that will aid us in analyzing phishing emails. We will: Look at tools that will aid us in examining email header information. Cover techniques to obtain hyperlinks in emails, expand the URLs if they're URL shortened. Look into tools to give us information about potentially malicious links without directly interacting with a malicious link. Cover techniques to obtain malicious attachments from phishing emails and use malware sandboxes to detonate the attachments to understand further what the attachment was designed to do. Warning

## Concept

Some of the pertinent information that we need to collect can be obtained visually from an email client or web client (such as Gmail, Yahoo!, etc.). But some information, such as the sender's IP address and reply-to information, can only be obtained via the email header. In Phishing Emails 1, we saw how to obtain this information manually by sifting through an email's source code. Below we'll look at some tools that will help us retrieve this information. First up to bat is a tool from Google that can assist us with analyzing email headers called Messageheader from the Google Admin Toolbox. https://toolbox.googleapps.com/apps/main/ Per the site, "Messageheader analyzes SMTP message headers,

## Objective

Reproduce the documented solution for Phishing Emails 3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Email body analysis
- Phishing Case 1
- Phishing Case 2
- Phishing Case 3

## Tools

nmap, netcat, strings, file, cyberchef

## Phases

### analysis: Email body analysis

Now it's time to direct your focus to the email body. This is where the malicious payload may be delivered to the recipient either as a link or an attachment. Links can be extracted manually, either directly from an HTML formatted email or by sifting through the raw email header. Below is an example of obtaining a link manually from an email by right-clicking the link and choosing Copy Link Location. The same can be accomplished with the assistance of a tool. One tool that can aid us with this t

Documented artifact:
Obtain the file's SHA256 hash

           
user@machine$ sha256sum Double\ Jackpot\ Slots\ Las\ Vegas.dot
c650f397a9193db6a2e1a273577d8d84c5668d03c06ba99b17e4f6617af4ee83  Double Jackpot Slots Las Vegas.dot

### analysis: Phishing Case 1

Scenario: You are a Level 1 SOC Analyst. Several suspicious emails have been forwarded to you from other coworkers. You must obtain details from each email for your team to implement the appropriate rules to prevent colleagues from receiving additional spam/phishing emails. Task: Use the tools discussed throughout this room (or use your own resources) to help you analyze each email header and email body. What brand was this email tailored to impersonate? netflix* What is the From email address?

**Expected:** ┌──(kali㉿kali)-[~]
└─$ mkdir phishing_examples
                                                                                                             
┌──(kali㉿kali)-[~]
└─$ cd phishing_examples 
                                                                                                             
┌──(kali㉿kali)-[~/phishing_examples]
└─$ ls
                                                                                                             
┌──(kali㉿kali)-[~/phishing_examples]
└─$ pwd                                
/home/kali/phishing_examples
                                                                                                             
┌──(kali㉿kali)-[~/phishing_examples]
└─$ nc -nvlp 4444 > Phish3Case1.eml      
Ncat: Version 7.92 ( https://nmap.org/ncat )
Ncat: Listening on :::4444
Ncat: Listening on 0.0.0.0:4444
Ncat: Connection from {target_ip}.
Ncat: Connection from {target_ip}:37680.
^C

### analysis: Phishing Case 2

Scenario: You are a Level 1 SOC Analyst. Several suspicious emails have been forwarded to you from other coworkers. You must obtain details from each email for your team to implement the appropriate rules to prevent colleagues from receiving additional spam/phishing emails. A malicious attachment from a phishing email inspected in the previous Phishing Room was uploaded to Any Run for analysis. Task: Investigate the analysis and answer the questions below. Link: https://app.any.run/tasks/8bfd4c5

Documented artifact:
press text report

https://any.run/report/cc6f1a04b10bcb168aeec8d870b97bd7c20fc161e8310b5bce1af8ed420e2c24/8bfd4c58-ec0d-4371-bfeb-52a334b69f59?_gl=1*1g6zzin*_ga*NjgzNjk4ODY4LjE2NTk0NjQ5NTI.*_ga_53KB74YDZR*MTY2NTc3Mjg3My42LjAuMTY2NTc3Mjg4Ni40Ny4wLjA.&_ga=2.205946577.357482081.1665772874-683698868.1659464952

and this is the link to get sha256 and more info

### analysis: Phishing Case 3

Scenario: You are a Level 1 SOC Analyst. Several suspicious emails have been forwarded to you from other coworkers. You must obtain details from each email for your team to implement the appropriate rules to prevent colleagues from receiving additional spam/phishing emails. A malicious attachment from a phishing email inspected in the previous Phishing Room was uploaded to Any Run for analysis. Task: Investigate the analysis and answer the questions below. Link: https://app.any.run/tasks/82d8adc

Documented artifact:
text report

https://any.run/report/5f94a66e0ce78d17afc2dd27fc17b44b3ffc13ac5f42d3ad6a5dcfb36715f3eb/82d8adc9-38a0-4f0e-a160-48a5e09a6e83?_gl=1*7iitki*_ga*NjgzNjk4ODY4LjE2NTk0NjQ5NTI.*_ga_53KB74YDZR*MTY2NTc3Mjg3My42LjEuMTY2NTc3NDA5Ni4zNi4wLjA.&_ga=2.166689148.357482081.1665772874-683698868.1659464952

MALICIOUS

    Equation Editor starts application (CVE-2017-11882)
        EQNEDT32.EXE (PID: 1068)

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Phishing Emails 3.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Phishing%20Emails%203.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# IDOR

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C5A3137550A8C7C`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: IDOR.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/IDOR.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** Unknown
**Difficulty:** 

## Description

In this room, you're going to learn what an IDOR vulnerability is, what they look like, how to find them and a practical task exploiting a real case scenario. What is an IDOR? IDOR stands for Insecure Direct Object Reference and is a type of access control vulnerability. This type of vulnerability can occur when a web server receives user-supplied input to retrieve objects (files, data, documents), too much trust has been placed on the input data, and it is not validated on the server-side to confirm the requested object belongs to the user requesting it. What does IDOR stand for? *Insecure Direct Object Reference*

## Concept

In this room, you're going to learn what an IDOR vulnerability is, what they look like, how to find them and a practical task exploiting a real case scenario. What is an IDOR? IDOR stands for Insecure Direct Object Reference and is a type of access control vulnerability. This type of vulnerability can occur when a web server receives user-supplied input to retrieve objects (files, data, documents), too much trust has been placed on the input data, and it is not validated on the server-side to confirm the requested object belongs to the user requesting it. What does IDOR stand for? *Insecure Direct Object Reference*

## Objective

Reproduce the documented solution for IDOR and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- An IDOR Example
- A Practical IDOR Example

## Tools

strings, file

## Phases

### analysis: An IDOR Example

Imagine you've just signed up for an online service, and you want to change your profile information. The link you click on goes to http://online-service.thm/profile?user_id=1305, and you can see your information. Curiosity gets the better of you, and you try changing the user_id value to 1000 instead (http://online-service.thm/profile?user_id=1000), and to your surprise, you can now see another user's information. You've now discovered an IDOR vulnerability! Ideally, there should be a check on

Documented artifact:
Changing the order ID from 1234 to 1000 has displayed another user's invoice, confirming an IDOR vulnerability on the website.
<REDACTED_FLAG>
https://onlinestore.thm/order/1000/invoice

### analysis: A Practical IDOR Example

Begin by pressing the Start Machine button; once started, click the below link and open it in a new browser tab: https://10-10-92-241.p.thmlabs.com Firstly you'll need to log in. To do this, click on the customer's section and create an account. Once logged in, click on the Your Account tab. The Your Account section gives you the ability to change your information such as username, email address and password. You'll notice the username and email fields pre-filled in with your information. We'll

Documented artifact:
https://10-10-92-241.p.thmlabs.com/api/v1/customer?id=3

**Expected:** returns in JSON format your user id, username and email address.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `IDOR.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/IDOR.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

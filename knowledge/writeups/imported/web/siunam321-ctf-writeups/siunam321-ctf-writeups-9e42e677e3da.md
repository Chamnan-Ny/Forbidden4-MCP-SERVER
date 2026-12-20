# Unprotected admin functionality with unpredictable URL

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3DD8D00F5ECB6B5`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Access-Control/AC-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Unprotected admin functionality with unpredictable URL! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Unprotected admin functionality with unpredictable URL! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Unprotected admin functionality with unpredictable URL and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

curl, file

## Phases

### exploitation: Exploitation

Home page: In the previous lab, we found an admin panel via robots.txt, let's do the same thing again: Hmm... The file doesn't exist. Let's view the source page: We can see something interesting here: When we click the Home link, it'll run a JavaScript code: If isAdmin is true, it creates a new link with the Admin panel, and the location is: /admin-fnrrou! Armed with above information, we can just go there! Now, we can delete user carlos!!

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Access-Control/AC-2]
└─# curl https://0a4f006f0487ca37c0a0910b00450047.web-security-academy.net/robots.txt
curl: (52) Empty reply from server
...
[...]

   Home|
   
      var isAdmin = false;
      if (isAdmin) {
      var topLinksTag = document.getElementsByClassName("top-links")[0];
      var adminPanelTag = document.createElement('a');
      adminPanelTag.setAttribute('href', '/admin-fnrrou');
      adminPanelTag.innerText = 'Admin panel';
      topLinksTag.append(adminPanelTag);
      var pTag = document.createElement('p');
      pTag.innerText = '|';
      topLinksTag.appendChild(pTag);
      }
   
   My account|

[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Access-Control/AC-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

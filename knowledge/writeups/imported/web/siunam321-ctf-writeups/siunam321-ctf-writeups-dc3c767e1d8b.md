# Stored XSS into HTML context with nothing encoded

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0DB299BF31FE0BB3`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Stored XSS into HTML context with nothing encoded! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Stored XSS into HTML context with nothing encoded! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Stored XSS into HTML context with nothing encoded and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Phases

### exploitation: Exploitation

Home page: In the home page, we can view other posts: And we can leave a comment: Let's try to injection some HTML code in the comment field: As you can see, our input became a real HTML tag! Now, try to injection a JavaScript function called alert(): Now whoever view this post, they will trigger our alert() JavaScript function, as our comment has been stored to the web application's database!

Documented artifact:

    
                                test | 29 December 2022
    
    Header1

### exploitation: Exploitation (command 2)

Home page: In the home page, we can view other posts: And we can leave a comment: Let's try to injection some HTML code in the comment field: As you can see, our input became a real HTML tag! Now, try to injection a JavaScript function called alert(): Now whoever view this post, they will trigger our alert() JavaScript function, as our comment has been stored to the web application's database!

Documented artifact:
alert(document.domain)

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

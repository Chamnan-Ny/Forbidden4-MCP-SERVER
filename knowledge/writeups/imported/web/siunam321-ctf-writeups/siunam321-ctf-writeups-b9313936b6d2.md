# Reflected XSS into a JavaScript string with single quote and backslash escaped

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AA955237AC4B40CC`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-21/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-21/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into a JavaScript string with single quote and backslash escaped! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into a JavaScript string with single quote and backslash escaped! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Reflected XSS into a JavaScript string with single quote and backslash escaped and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: In here, we can see there is a search box. Let's try to search something: As you can see, our input is reflected to the web page. View source page: In here, the searchTerms is inside the document.write JavaScript function's string. Let's try to escape it: However, it escaped ". How about \? Same. Which means we need to use event handlers: Hence the application's JavaScript will be: Let's try it: Nice!

Documented artifact:

    
        
        Search
    

    var searchTerms = 'test';
    document.write('');

### exploitation: Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's try to search something: As you can see, our input is reflected to the web page. View source page: In here, the searchTerms is inside the document.write JavaScript function's string. Let's try to escape it: However, it escaped ". How about \? Same. Which means we need to use event handlers: Hence the application's JavaScript will be: Let's try it: Nice!

Documented artifact:
>'+'alert(document.domain)'

### exploitation: Exploitation (command 3)

Home page: In here, we can see there is a search box. Let's try to search something: As you can see, our input is reflected to the web page. View source page: In here, the searchTerms is inside the document.write JavaScript function's string. Let's try to escape it: However, it escaped ". How about \? Same. Which means we need to use event handlers: Hence the application's JavaScript will be: Let's try it: Nice!

Documented artifact:

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-21/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-21/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

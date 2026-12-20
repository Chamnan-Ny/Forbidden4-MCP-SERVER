# Reflected XSS into a JavaScript string with angle brackets HTML encoded

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-881A2BFA2F8F952B`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-9/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-9/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into a JavaScript string with angle brackets HTML encoded! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into a JavaScript string with angle brackets HTML encoded! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Reflected XSS into a JavaScript string with angle brackets HTML encoded and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: In here, we can there is a search box. Let's search something: As you can see, our input is reflected to the web page. Let's try to inject a JavaScript code that calls function alert(): View source page: In here, we can see that our <> were HTML encoded. Also, our input is being parsed to the document.write. Let's try to break that JavaScript string: View source page: Hmm... Looks like we can't use <>'". To breaking out of a string literal, we can use: The '; is to end the string and

Documented artifact:
alert(document.domain)

### exploitation: Exploitation (command 2)

Home page: In here, we can there is a search box. Let's search something: As you can see, our input is reflected to the web page. Let's try to inject a JavaScript code that calls function alert(): View source page: In here, we can see that our <> were HTML encoded. Also, our input is being parsed to the document.write. Let's try to break that JavaScript string: View source page: Hmm... Looks like we can't use <>'". To breaking out of a string literal, we can use: The '; is to end the string and

Documented artifact:

    0 search results for '&lt;script&gt;alert(document.domain)&lt;/script&gt;'
    

    
        
        Search
    

    var searchTerms = '&lt;script&gt;alert(document.domain)&lt;/script&gt;';
    document.write('');

### exploitation: Exploitation (command 3)

Home page: In here, we can there is a search box. Let's search something: As you can see, our input is reflected to the web page. Let's try to inject a JavaScript code that calls function alert(): View source page: In here, we can see that our <> were HTML encoded. Also, our input is being parsed to the document.write. Let's try to break that JavaScript string: View source page: Hmm... Looks like we can't use <>'". To breaking out of a string literal, we can use: The '; is to end the string and

Documented artifact:
'" onload=alert(document.domain) close="

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-9/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-9/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

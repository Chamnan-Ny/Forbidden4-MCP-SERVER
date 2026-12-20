# Reflected XSS into a JavaScript string with angle brackets and double quotes HTML-encoded and single quotes escaped

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7521527AB13D3EC6`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-22/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-22/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into a JavaScript string with angle brackets and double quotes HTML-encoded and single quotes escaped! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into a JavaScript string with angle brackets and double quotes HTML-encoded and single quotes escaped! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Reflected XSS into a JavaScript string with angle brackets and double quotes HTML-encoded and single quotes escaped and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: In here, the source (input) is being parsed to the document.write sink. Let's try to inject an XSS payload: As you can see, our <> is HTML encoded. Let's try to break out of the JavaScript code: However, our ' is being escaped. We can try to escape the \: So the result will be: Nice!

Documented artifact:

    
        
        Search
    

    var searchTerms = 'test';
    document.write('');

### exploitation: Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: In here, the source (input) is being parsed to the document.write sink. Let's try to inject an XSS payload: As you can see, our <> is HTML encoded. Let's try to break out of the JavaScript code: However, our ' is being escaped. We can try to escape the \: So the result will be: Nice!

Documented artifact:

### exploitation: Exploitation (command 3)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: In here, the source (input) is being parsed to the document.write sink. Let's try to inject an XSS payload: As you can see, our <> is HTML encoded. Let's try to break out of the JavaScript code: However, our ' is being escaped. We can try to escape the \: So the result will be: Nice!

```js
';alert(document.domain)//
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-22/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-22/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

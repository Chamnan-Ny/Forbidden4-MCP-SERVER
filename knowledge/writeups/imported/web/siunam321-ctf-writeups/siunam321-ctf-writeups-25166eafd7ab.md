# DOM XSS in jQuery anchor href attribute sink using location.search source

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6489672370E05691`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-5/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-5/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS in jQuery anchor href attribute sink using location.search source! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS in jQuery anchor href attribute sink using location.search source! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for DOM XSS in jQuery anchor href attribute sink using location.search source and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Phases

### exploitation: Exploitation

Home page: Feedback page: View source page: In here, we see the form uses the jQuery library's $ selector function to find an anchor element, and changes its href attribute using data from location.search, which is the GET parameter returnPath. Now, in jQuery, the attr() function can change the attributes of DOM elements. If data is read from a user-controlled source like the URL, then passed to the attr() function, then it may be possible to manipulate the value sent to cause XSS. To injection

Documented artifact:

    
        
            Home|
            Submit feedback|
        
    
    
    
    Submit feedback
    
        
        Name:
        
        Email:
        
        Subject:
        
        Message:
        
        
            Submit feedback
        
        
        
        
            Back

**Expected:** we see the form uses the jQuery library's $ selector function to find an anchor element, and changes its href attribute using data from location.

### exploitation: Exploitation (command 2)

Home page: Feedback page: View source page: In here, we see the form uses the jQuery library's $ selector function to find an anchor element, and changes its href attribute using data from location.search, which is the GET parameter returnPath. Now, in jQuery, the attr() function can change the attributes of DOM elements. If data is read from a user-controlled source like the URL, then passed to the attr() function, then it may be possible to manipulate the value sent to cause XSS. To injection

```js
javascript:alert(document.cookie)
```

**Expected:** we see the form uses the jQuery library's $ selector function to find an anchor element, and changes its href attribute using data from location.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-5/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-5/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

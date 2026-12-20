# DOM XSS in document.write sink using source location.search inside a select element

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB24CFB8FD5FF191`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-10/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-10/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS in document.write sink using source location.search inside a select element! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS in document.write sink using source location.search inside a select element! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for DOM XSS in document.write sink using source location.search inside a select element and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Let's view the of those products: In here, we can see there is a Check stock button. Let's click on it and intercept the request via Burp Suite: When we clicked that button, it'll send a POST request to /product/stock, with parameter productId and storeId. View source page: Let's look at the form's JavaScript codes: store = our URL GET parameter storeId If store is set, then use document.write sink to write tag with storeId Since we have control of storeId GET parameter, we can try to

Documented artifact:

    
    
        var stores = ["London","Paris","Milan"];
        var store = (new URLSearchParams(window.location.search)).get('storeId');
        document.write('');
        if(store) {
            document.write(''+store+'');
        }
        for(var i=0;i'+stores[i]+'');
        }
        document.write('');
    
    Check stock

### exploitation: Exploitation (command 2)

Home page: Let's view the of those products: In here, we can see there is a Check stock button. Let's click on it and intercept the request via Burp Suite: When we clicked that button, it'll send a POST request to /product/stock, with parameter productId and storeId. View source page: Let's look at the form's JavaScript codes: store = our URL GET parameter storeId If store is set, then use document.write sink to write tag with storeId Since we have control of storeId GET parameter, we can try to

Documented artifact:
alert(document.domain)

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-10/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-10/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

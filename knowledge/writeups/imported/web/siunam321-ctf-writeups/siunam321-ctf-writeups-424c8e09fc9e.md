# DOM XSS in innerHTML sink using source location.search

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-08F9DEFB26D0E941`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-4/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS in innerHTML sink using source location.search! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS in innerHTML sink using source location.search! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for DOM XSS in innerHTML sink using source location.search and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Phases

### exploitation: Exploitation

Home page: In the home page, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: In here, the JavaScript will do: query = URL's GET parameter search value If query is set, then call function doSearchQuery(query) Function doSearchQuery(query) will get the HTML content of element searchMessage, which is the tag To inject alert() JavaScript function, we first need to know that innerHTML sink(Dangerous JavaScript functio

Documented artifact:

    
        1 search results for '
        test
        '
    
    
        function doSearchQuery(query) {
            document.getElementById('searchMessage').innerHTML = query;
        }
        var query = (new URLSearchParams(window.location.search)).get('search');
        if(query) {
            doSearchQuery(query);
        }

### exploitation: Exploitation (command 2)

Home page: In the home page, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: In here, the JavaScript will do: query = URL's GET parameter search value If query is set, then call function doSearchQuery(query) Function doSearchQuery(query) will get the HTML content of element searchMessage, which is the tag To inject alert() JavaScript function, we first need to know that innerHTML sink(Dangerous JavaScript functio

Documented artifact:

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-4/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

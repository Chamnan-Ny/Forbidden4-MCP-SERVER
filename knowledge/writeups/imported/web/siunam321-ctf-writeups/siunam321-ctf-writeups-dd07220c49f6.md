# DOM XSS in document.write sink using source location.search

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED2B7E9E32AE47E1`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-3/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS in document.write sink using source location.search! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS in document.write sink using source location.search! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for DOM XSS in document.write sink using source location.search and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Phases

### exploitation: Exploitation

Home page: In here, we can see there is a search box. Let's search something: As you can see, we can clicked the Search button, it'll send a GET request to /, with parameter search, and that parameter value is reflected to the web page. Also, in the view souce page, we can see that it's using JavaScript to implement the reflected search text: When function trackSearch(query) is called, it'll: Write an tag to the page query = a new object that searches GET parameter search Armed with above inform

Documented artifact:

    
        
        Search
    

    function trackSearch(query) {
        document.write('');
    }
    var query = (new URLSearchParams(window.location.search)).get('search');
    if(query) {
        trackSearch(query);
    }

### exploitation: Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's search something: As you can see, we can clicked the Search button, it'll send a GET request to /, with parameter search, and that parameter value is reflected to the web page. Also, in the view souce page, we can see that it's using JavaScript to implement the reflected search text: When function trackSearch(query) is called, it'll: Write an tag to the page query = a new object that searches GET parameter search Armed with above inform

Documented artifact:
'">document.write("alert(document.domain)");

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-3/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

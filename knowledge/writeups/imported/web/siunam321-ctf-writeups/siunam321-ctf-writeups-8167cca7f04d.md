# Finding and exploiting an unused API endpoint

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-28237CBEE72EB547`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/API-Testing/API-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/API-Testing/API-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Finding and exploiting an unused API endpoint! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Finding and exploiting an unused API endpoint! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Finding and exploiting an unused API endpoint and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Exploitation

## Tools

burpsuite, file

## Phases

### enumeration: Enumeration

Home page: In here, we can purchase some products. We can also go to "My account" to login as user wiener: As for API testing, we can also gather a lot of information by browsing applications that use the API. This is often worth doing even if we have access to API documentation, as sometimes documentation may be inaccurate or out of date. We can use Burp Scanner to crawl the application, then manually investigate interesting attack surface using Burp's browser. While browsing the application, l

**Expected:** [...]
const loadPricing = (productId) => {
    const url = new URL(location);
    fetch(`//${url.host}/api/products/${encodeURIComponent(productId)}/price`)
        .then(res => res.json())
        .then(handleResponse(getAddToCartForm()));
};
[...]

### exploitation: Exploitation

Once we've identified API endpoints, interact with them using Burp Repeater and Burp Intruder. This enables us to observe the API's behavior and discover additional attack surface. For example, we could investigate how the API responds to changing the HTTP method and media type. As we interact with the API endpoints, review error messages and other responses closely. Sometimes these include information that we can use to construct a valid HTTP request. The HTTP method specifies the action to be

**Expected:** {"price": 49}

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/API-Testing/API-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/API-Testing/API-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

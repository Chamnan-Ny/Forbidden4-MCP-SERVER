# Detecting NoSQL injection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A40B879123A65A48`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/NoSQL-Injection/NoSQLi-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/NoSQL-Injection/NoSQLi-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Detecting NoSQL injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Detecting NoSQL injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Detecting NoSQL injection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)
- Exploitation

## Tools

burpsuite, strings

## Phases

### enumeration: Enumeration

Home page: In here, we can filter which products we want. Burp Suite HTTP history: When we clicked the "Gifts" button, it'll send a GET request to /filter with parameter category. Hmm... It seems like the /filter endpoint is interacting with the database, and search for "Gifts" related products. That being said, let's hunt for SQL/NoSQL injection! Detecting syntax injection in MongoDB: Consider a shopping application that displays products in different categories. When the user selects the Fizzy

Documented artifact:
https://insecure-website.com/product/lookup?category=fizzy

### enumeration: Enumeration (command 2)

Home page: In here, we can filter which products we want. Burp Suite HTTP history: When we clicked the "Gifts" button, it'll send a GET request to /filter with parameter category. Hmm... It seems like the /filter endpoint is interacting with the database, and search for "Gifts" related products. That being said, let's hunt for SQL/NoSQL injection! Detecting syntax injection in MongoDB: Consider a shopping application that displays products in different categories. When the user selects the Fizzy

```javascript
this.category == 'fizzy'
```

### enumeration: Enumeration (command 3)

Home page: In here, we can filter which products we want. Burp Suite HTTP history: When we clicked the "Gifts" button, it'll send a GET request to /filter with parameter category. Hmm... It seems like the /filter endpoint is interacting with the database, and search for "Gifts" related products. That being said, let's hunt for SQL/NoSQL injection! Detecting syntax injection in MongoDB: Consider a shopping application that displays products in different categories. When the user selects the Fizzy

Documented artifact:
'"`{
;$Foo}
$Foo \xYZ

### exploitation: Exploitation

Confirming conditional behavior: After detecting a vulnerability, the next step is to determine whether you can influence boolean conditions using NoSQL syntax. To test this, send two requests, one with a false condition and one with a true condition. For example you could use the conditional statements ' && 0 && 'x and ' && 1 && 'x as follows: If the application behaves differently, this suggests that the false condition impacts the query logic, but the true condition doesn't. This indicates th

Documented artifact:
https://insecure-website.com/product/lookup?category=fizzy'+%26%26+0+%26%26+'x

**Expected:** ' && 0 && 'x

### exploitation: Exploitation (command 2)

Confirming conditional behavior: After detecting a vulnerability, the next step is to determine whether you can influence boolean conditions using NoSQL syntax. To test this, send two requests, one with a false condition and one with a true condition. For example you could use the conditional statements ' && 0 && 'x and ' && 1 && 'x as follows: If the application behaves differently, this suggests that the false condition impacts the query logic, but the true condition doesn't. This indicates th

Documented artifact:
https://insecure-website.com/product/lookup?category=fizzy'+%26%26+1+%26%26+'x

**Expected:** ' && 0 && 'x

### exploitation: Exploitation (command 3)

Confirming conditional behavior: After detecting a vulnerability, the next step is to determine whether you can influence boolean conditions using NoSQL syntax. To test this, send two requests, one with a false condition and one with a true condition. For example you could use the conditional statements ' && 0 && 'x and ' && 1 && 'x as follows: If the application behaves differently, this suggests that the false condition impacts the query logic, but the true condition doesn't. This indicates th

Documented artifact:
https://insecure-website.com/product/lookup?category=fizzy%27%7c%7c%31%7c%7c%27

**Expected:** ' && 0 && 'x

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/NoSQL-Injection/NoSQLi-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/NoSQL-Injection/NoSQLi-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

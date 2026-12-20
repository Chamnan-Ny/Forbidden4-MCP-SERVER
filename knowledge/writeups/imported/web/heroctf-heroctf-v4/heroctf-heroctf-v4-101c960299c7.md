# BlackCat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D4FD03449E506C42`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Web/BlackCat/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Web/BlackCat/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

When we arrive on the challenge, we see a page that invite us to enter our email to join the event, when we send it, we receive this : So the website invite us to use curl, first, we will inspect the request to see how to forge our curl request : So this give us the following curl request : So let's check if we are verify ! We have to wait 3 days, but we need the place of this event right now ! We can check for several vulnerabilities (yes there is a self-xss on this website but it's useless). After testing, we found this : Let's try a SQL injection : Let's try to test the secret that the API gave us : This didn't work, so we can control the secret too ! See : What we know here ? The table c

## Concept

When we arrive on the challenge, we see a page that invite us to enter our email to join the event, when we send it, we receive this : So the website invite us to use curl, first, we will inspect the request to see how to forge our curl request : So this give us the following curl request : So let's check if we are verify ! We have to wait 3 days, but we need the place of this event right now ! We can check for several vulnerabilities (yes there is a self-xss on this website but it's useless). After testing, we found this : Let's try a SQL injection : Let's try to test the secret that the API gave us : This didn't work, so we can control the secret too ! See : What we know here ? The table c

## Objective

Reproduce the documented solution for BlackCat and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

curl

## Phases

### exploitation: Solve

When we arrive on the challenge, we see a page that invite us to enter our email to join the event, when we send it, we receive this : So the website invite us to use curl, first, we will inspect the request to see how to forge our curl request : So this give us the following curl request : So let's check if we are verify ! We have to wait 3 days, but we need the place of this event right now ! We can check for several vulnerabilities (yes there is a self-xss on this website but it's useless). A

```bash
curl https://blackcat.web.heroctf.fr/api/newsletter.php -X POST --data "email=worty@heroctf.fr"

{"ok":"Check at /api/check.php with your email as get parameter and this secret: <REDACTED_SECRET> as get parameter too, to check if you've been accepted.Example: https://blackcat.web.heroctf.fr/api/check.php?email=worty@blackcat.fr&secret=<REDACTED_SECRET>"}
```

**Fallback:** If we try to inject a new tuple of values in the insert statement with two values, this will fail, so we're missing at least 1 column.

### exploitation: Solve (command 2)

When we arrive on the challenge, we see a page that invite us to enter our email to join the event, when we send it, we receive this : So the website invite us to use curl, first, we will inspect the request to see how to forge our curl request : So this give us the following curl request : So let's check if we are verify ! We have to wait 3 days, but we need the place of this event right now ! We can check for several vulnerabilities (yes there is a self-xss on this website but it's useless). A

```bash
curl https://blackcat.web.heroctf.fr/api/check.php?email=worty@heroctf.fr&secret=<REDACTED_SECRET>

{"err":"You have not been verified yet. You have to wait 3 days in view of your enrolment date."}
```

**Fallback:** If we try to inject a new tuple of values in the insert statement with two values, this will fail, so we're missing at least 1 column.

### exploitation: Solve (command 3)

When we arrive on the challenge, we see a page that invite us to enter our email to join the event, when we send it, we receive this : So the website invite us to use curl, first, we will inspect the request to see how to forge our curl request : So this give us the following curl request : So let's check if we are verify ! We have to wait 3 days, but we need the place of this event right now ! We can check for several vulnerabilities (yes there is a self-xss on this website but it's useless). A

```bash
curl https://blackcat.web.heroctf.fr/api/newsletter.php -X POST --data "email='"

{"error":"An error occured, try again"}
```

**Fallback:** If we try to inject a new tuple of values in the insert statement with two values, this will fail, so we're missing at least 1 column.

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Web/BlackCat/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Web/BlackCat/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Plaid CTF 2014: PolygonShifter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F97984732E75299A`
> Repository: ctfs/write-ups-2014
> Original path: plaid-ctf-2014/polygonshifter/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/polygonshifter/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Plaid CTF 2014
**Difficulty:** 

## Description

Looking into the source code, we learn that there is a ‘secret’ admin account: Let’s try to log in to this admin account. We don’t have the credentials, so we’ll try SQL injection instead: Username: admin' OR 'a'='a Password: <REDACTED_SECRET> Great, we’re logged in! We are welcomed with the following message: Hello, admin!! My password is the flag! It seems like we need to find the password using SQL injection. Let’s peek into the source code some more: Okay, we cannot use the ids or names of these fields to automate the process since they change for every request. No problem — we don’t really need those anyway. The source code doesn’t seem to have any more input fields, so we can just input our usern

## Concept

Looking into the source code, we learn that there is a ‘secret’ admin account: Let’s try to log in to this admin account. We don’t have the credentials, so we’ll try SQL injection instead: Username: admin' OR 'a'='a Password: <REDACTED_SECRET> Great, we’re logged in! We are welcomed with the following message: Hello, admin!! My password is the flag! It seems like we need to find the password using SQL injection. Let’s peek into the source code some more: Okay, we cannot use the ids or names of these fields to automate the process since they change for every request. No problem — we don’t really need those anyway. The source code doesn’t seem to have any more input fields, so we can just input our usern

## Objective

Reproduce the documented solution for Plaid CTF 2014: PolygonShifter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Phases

### analysis: Write-up

Looking into the source code, we learn that there is a ‘secret’ admin account: Let’s try to log in to this admin account. We don’t have the credentials, so we’ll try SQL injection instead: Username: admin' OR 'a'='a Password: <REDACTED_SECRET> Great, we’re logged in! We are welcomed with the following message: Hello, admin!! My password is the flag! It seems like we need to find the password using SQL injection. Let’s peek into the source code some more: Okay, we cannot use the ids or names of these fields

Documented artifact:

    To demonstrate our technology, we have a form that is protected with our solution. Humans shall pass, but bots will FAIL.
    Test account is test / test
    For admin interface, admin / ???????-->

### analysis: Write-up (command 2)

Looking into the source code, we learn that there is a ‘secret’ admin account: Let’s try to log in to this admin account. We don’t have the credentials, so we’ll try SQL injection instead: Username: admin' OR 'a'='a Password: <REDACTED_SECRET> Great, we’re logged in! We are welcomed with the following message: Hello, admin!! My password is the flag! It seems like we need to find the password using SQL injection. Let’s peek into the source code some more: Okay, we cannot use the ids or names of these fields

Documented artifact:
A friendly login form; not so friendly for bots!

    
        Username
        
        Password

### analysis: Write-up (command 3)

Looking into the source code, we learn that there is a ‘secret’ admin account: Let’s try to log in to this admin account. We don’t have the credentials, so we’ll try SQL injection instead: Username: admin' OR 'a'='a Password: <REDACTED_SECRET> Great, we’re logged in! We are welcomed with the following message: Hello, admin!! My password is the flag! It seems like we need to find the password using SQL injection. Let’s peek into the source code some more: Okay, we cannot use the ids or names of these fields

```js
var arr = document.getElementsByTagName('input');
arr[0].value = 'admin';
arr[1].value = "' or (password LIKE '%a%') and 1='1";
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `plaid-ctf-2014/polygonshifter/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/polygonshifter/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

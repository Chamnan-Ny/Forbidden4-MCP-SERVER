# PwnQL #1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-14CB13CFB9ECD6AB`
> Repository: blackviking27/CTFs
> Original path: HeroCTF 2021/Pwnql#1_writeup.md
> Source: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/HeroCTF%202021/Pwnql#1_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** HeroCTF 2021
**Difficulty:** 

## Description

Going to the website gives a login page. If you look at the source code then you will see this comment . Navigating to /login.php.bak downloads the file for us. login.php.bak Looking at the query we see that the password field is using the LIKE operator wich means we could use wildcards like '%' and '_'. Which means '%' can match the password exactly, thus the cred is admin:%

## Concept

Going to the website gives a login page. If you look at the source code then you will see this comment . Navigating to /login.php.bak downloads the file for us. login.php.bak Looking at the query we see that the password field is using the LIKE operator wich means we could use wildcards like '%' and '_'. Which means '%' can match the password exactly, thus the cred is admin:%

## Objective

Reproduce the documented solution for PwnQL #1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Going to the website gives a login page. If you look at the source code then you will see this comment . Navigating to /login.php.bak downloads the file for us. login.php.bak Looking at the query we see that the password field is using the LIKE operator wich means we could use wildcards like '%' and '_'. Which means '%' can match the password exactly, thus the cred is admin:%

Documented artifact:
prepare($sql, array(PDO::ATTR_CURSOR => PDO::CURSOR_FWDONLY));
    $sth->execute(array(':username' => $username, ':password' => $password));
    $users = $sth->fetchAll();

    if (count($users) === 1) {
        $msg = 'Welcome back admin ! Here is your flag : ' . FLAG;
    } else {
        $msg = 'Wrong username or password.';
    }
}

**Expected:** we see that the password field is using the LIKE operator wich means we could use wildcards like '%' and '_'.

## Source

- Repository: `blackviking27/CTFs`
- Path: `HeroCTF 2021/Pwnql#1_writeup.md`
- Commit: `0d046ea37c80546455805106ad6c6e520049f9c9`
- URL: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/HeroCTF%202021/Pwnql#1_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

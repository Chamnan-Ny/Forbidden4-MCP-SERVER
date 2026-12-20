# massive

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C8772B933A97504F`
> Repository: siunam321/CTF-Writeups
> Original path: Incognito-4.0/Web/massive/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Incognito-4.0/Web/massive/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★☆

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★☆

## Objective

Reproduce the documented solution for massive and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Exploitation
- Exploitation (command 2)

## Tools

burpsuite

## Phases

### enumeration: Enumeration

Home page: In here, we can register an account and check email. Register: When we clicked on the "Register" button, it'll send a POST request to /register, with parameter email and password. Check email: When we clicked on the "Check Email" account, it'll send a GET request to /checkuser, with parameter email. Let's try to register an account! Then, we can go to /login to login: After that, we can go to / to test the check email function: It returns a JSON data! Hmm... It seems like our goal is

Documented artifact:
{
    "exists":true,
    "isAdmin":false
}

**Expected:** [...]
Register

    
        Email:
        
    
    
        Password:
        
    
    <REDACTED_SECRET>

[...]
...
[...]
Check Email

    
        Email:
        
    
    Check Email

[...]

### exploitation: Exploitation

Now, we can try to do SQL injection to perform authenication bypass: However, it'll be blocked by the client-side filter in . To bypass that, we can simply use Burp Suite's Repeater: It seems like it doesn't vulnerable to SQL injection? Hmm... Based on my experience, we can also try second order SQL injection. To do so, we first need to register an account, which contains SQL injection payload, then use the check email function to see anything weird. We can assume it's using MySQL and the regist

Documented artifact:
INSERT INTO users VALUES ('password', 'username');

### exploitation: Exploitation (command 2)

Now, we can try to do SQL injection to perform authenication bypass: However, it'll be blocked by the client-side filter in . To bypass that, we can simply use Burp Suite's Repeater: It seems like it doesn't vulnerable to SQL injection? Hmm... Based on my experience, we can also try second order SQL injection. To do so, we first need to register an account, which contains SQL injection payload, then use the check email function to see anything weird. We can assume it's using MySQL and the regist

Documented artifact:
SELECT * FROM users WHERE username='username';

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Incognito-4.0/Web/massive/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Incognito-4.0/Web/massive/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

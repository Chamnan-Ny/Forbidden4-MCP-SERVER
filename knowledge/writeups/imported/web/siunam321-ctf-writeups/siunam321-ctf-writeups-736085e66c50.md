# More SQLi

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FBE18719973F5E0D`
> Repository: siunam321/CTF-Writeups
> Original path: picoCTF-2023/Web-Exploitation/More-SQLi/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Web-Exploitation/More-SQLi/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for More SQLi and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)
- Exploitation

## Phases

### enumeration: Enumeration

Home page: In here, we see there's a login page. Let's try to login! Oh! It returned something: Whenever I deal with a login page, I always try SQL injection authentication bypass. Armed with the above SQL query, we can try to bypass the authentication by sending the following payload: The ' will escape the string, like 'test' injected'. Then, the OR 1=1 SQL statement will always evaluate to True, which means we can pass the WHERE clause's check. Finally, the -- - is to commented out the rest of

Documented artifact:
SELECT id FROM users WHERE password = 'test' AND username = 'test'

**Expected:** we see there's a login page.

### enumeration: Enumeration (command 2)

Home page: In here, we see there's a login page. Let's try to login! Oh! It returned something: Whenever I deal with a login page, I always try SQL injection authentication bypass. Armed with the above SQL query, we can try to bypass the authentication by sending the following payload: The ' will escape the string, like 'test' injected'. Then, the OR 1=1 SQL statement will always evaluate to True, which means we can pass the WHERE clause's check. Finally, the -- - is to commented out the rest of

Documented artifact:
' OR 1=1-- -

**Expected:** we see there's a login page.

### enumeration: Enumeration (command 3)

Home page: In here, we see there's a login page. Let's try to login! Oh! It returned something: Whenever I deal with a login page, I always try SQL injection authentication bypass. Armed with the above SQL query, we can try to bypass the authentication by sending the following payload: The ' will escape the string, like 'test' injected'. Then, the OR 1=1 SQL statement will always evaluate to True, which means we can pass the WHERE clause's check. Finally, the -- - is to commented out the rest of

Documented artifact:
SELECT id FROM users WHERE password = 'test' AND username = '' OR 1=1-- -'

**Expected:** we see there's a login page.

### exploitation: Exploitation

Armed with above information, we can try to inject SQL query in the search office function. When I deal with SQL injection, I'll first try Union-based SQL injection. In the "Welcome" page, it has 3 columns: city, address, phone. So, I'll assume there are 3 columns. Then, we can use UNION clause try to exploit it: After some trial and error, I found that that function is vulnerable to UNION-based SQL injection: Hmm... No error. Let's verify those columns are accepting string data type: Nice! We c

Documented artifact:
' UNION ALL SELECT NULL,NULL,NULL-- -

### exploitation: Exploitation (command 2)

Armed with above information, we can try to inject SQL query in the search office function. When I deal with SQL injection, I'll first try Union-based SQL injection. In the "Welcome" page, it has 3 columns: city, address, phone. So, I'll assume there are 3 columns. Then, we can use UNION clause try to exploit it: After some trial and error, I found that that function is vulnerable to UNION-based SQL injection: Hmm... No error. Let's verify those columns are accepting string data type: Nice! We c

Documented artifact:
' UNION ALL SELECT 'string1','string2','string3'-- -

### exploitation: Exploitation (command 3)

Armed with above information, we can try to inject SQL query in the search office function. When I deal with SQL injection, I'll first try Union-based SQL injection. In the "Welcome" page, it has 3 columns: city, address, phone. So, I'll assume there are 3 columns. Then, we can use UNION clause try to exploit it: After some trial and error, I found that that function is vulnerable to UNION-based SQL injection: Hmm... No error. Let's verify those columns are accepting string data type: Nice! We c

Documented artifact:
' UNION ALL SELECT sqlite_version(),NULL,NULL-- -

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoCTF-2023/Web-Exploitation/More-SQLi/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Web-Exploitation/More-SQLi/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

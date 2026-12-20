---
id: challenge-more-sqli-47e6e7
name: More SQLi
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [more sqli, sql_injection, picoctf, more, sqli]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-736085e66c50
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# More SQLi

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-736085e66c50.json` (`TECH-FBE18719973F5E0D`)
**Source validation:** `imported`

## When to use

- More SQLi
- sql_injection
- picoCTF

## Steps

### 1. Enumeration

Home page: In here, we see there's a login page. Let's try to login! Oh! It returned something: Whenever I deal with a login page, I always try SQL injection authentication bypass. Armed with the above SQL query, we can try to bypass the authentication by sending the following payload: The ' will escape the string, like 'test' injected'. Then, the OR 1=1 SQL statement will always evaluate to True, which means we can pass the WHERE clause's check. Finally, the -- - is to commented out the rest of Documented artifact: SELECT id FROM users WHERE password = 'test' AND username = 'test'

**Expected:** we see there's a login page.

### 2. Enumeration (command 2)

Home page: In here, we see there's a login page. Let's try to login! Oh! It returned something: Whenever I deal with a login page, I always try SQL injection authentication bypass. Armed with the above SQL query, we can try to bypass the authentication by sending the following payload: The ' will escape the string, like 'test' injected'. Then, the OR 1=1 SQL statement will always evaluate to True, which means we can pass the WHERE clause's check. Finally, the -- - is to commented out the rest of Documented artifact: ' OR 1=1-- -

**Expected:** we see there's a login page.

### 3. Enumeration (command 3)

Home page: In here, we see there's a login page. Let's try to login! Oh! It returned something: Whenever I deal with a login page, I always try SQL injection authentication bypass. Armed with the above SQL query, we can try to bypass the authentication by sending the following payload: The ' will escape the string, like 'test' injected'. Then, the OR 1=1 SQL statement will always evaluate to True, which means we can pass the WHERE clause's check. Finally, the -- - is to commented out the rest of Documented artifact: SELECT id FROM users WHERE password = 'test' AND username = '' OR 1=1-- -'

**Expected:** we see there's a login page.

### 4. Exploitation

Armed with above information, we can try to inject SQL query in the search office function. When I deal with SQL injection, I'll first try Union-based SQL injection. In the "Welcome" page, it has 3 columns: city, address, phone. So, I'll assume there are 3 columns. Then, we can use UNION clause try to exploit it: After some trial and error, I found that that function is vulnerable to UNION-based SQL injection: Hmm... No error. Let's verify those columns are accepting string data type: Nice! We c Documented artifact: ' UNION ALL SELECT NULL,NULL,NULL-- -

### 5. Exploitation (command 2)

Armed with above information, we can try to inject SQL query in the search office function. When I deal with SQL injection, I'll first try Union-based SQL injection. In the "Welcome" page, it has 3 columns: city, address, phone. So, I'll assume there are 3 columns. Then, we can use UNION clause try to exploit it: After some trial and error, I found that that function is vulnerable to UNION-based SQL injection: Hmm... No error. Let's verify those columns are accepting string data type: Nice! We c Documented artifact: ' UNION ALL SELECT 'string1','string2','string3'-- -

### 6. Exploitation (command 3)

Armed with above information, we can try to inject SQL query in the search office function. When I deal with SQL injection, I'll first try Union-based SQL injection. In the "Welcome" page, it has 3 columns: city, address, phone. So, I'll assume there are 3 columns. Then, we can use UNION clause try to exploit it: After some trial and error, I found that that function is vulnerable to UNION-based SQL injection: Hmm... No error. Let's verify those columns are accepting string data type: Nice! We c Documented artifact: ' UNION ALL SELECT sqlite_version(),NULL,NULL-- -

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

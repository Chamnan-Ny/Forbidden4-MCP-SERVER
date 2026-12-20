# Bumblebee

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AA99E91AA9589FDA`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Sherlocks/DFIR/bumblebee/Bumblebee_writeup.pdf
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/DFIR/bumblebee/Bumblebee_writeup.pdf
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

To do the initial analysis the file was opened in . We first looked for areas within the database where useful information can be contained and found and To get the schema we ran the following command: This identified the useful fields To identify the users within the system we searched through table using the following search: This search revealed two users that could be contractors and , where only has actively been logged in and his IP address was , we now use this to correlate logs across the database and . We now search through the table and find a single post by the IP address and the user_id of , we can do this nicely with an SQL inner join as follows. We can export the data from the

## Concept

To do the initial analysis the file was opened in . We first looked for areas within the database where useful information can be contained and found and To get the schema we ran the following command: This identified the useful fields To identify the users within the system we searched through table using the following search: This search revealed two users that could be contractors and , where only has actively been logged in and his IP address was , we now use this to correlate logs across the database and . We now search through the table and find a single post by the IP address and the user_id of , we can do this nicely with an SQL inner join as follows. We can export the data from the

## Objective

Reproduce the documented solution for Bumblebee and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- 3. What is the
- 5. When did the contractor log into the forum as the administrator?
- 8. What time did the contractor add themselves to the Administrator group?

## Tools

python, file

## Phases

### analysis: Initial Analysis

To do the initial analysis the file was opened in . We first looked for areas within the database where useful information can be contained and found and To get the schema we ran the following command: This identified the useful fields To identify the users within the system we searched through table using the following search: This search revealed two users that could be contractors and , where only has actively been logged in and his IP address was , we now use this to correlate logs across th

Documented artifact:
http://{target_ip}/update.php

**Expected:** phpbb.sqlite3
DB Browser for SQLite
...
phpbb_users
phpbb_log
...
user_id,username,user_email,user_lastvisit,user_ip
...
phpbb_users
...
apoole
apoole1
apoole1
...
{target_ip}
...
access.log
...
phpbb_posts
{target_ip}
...
52
...
post_text
...
Greetings everyone,
...
I am just a visiting IT Contractor, it's a fantastic company y'all have here.
I hope to work with you all again soon.
...
Regards,
Alex Poole
...
phpbb_token
...
hidden
zbzbz1234
...
sethidden()
...
hidden
true
...
sethidden()
POST
...
phpbb_config
...
ldap_password
...
Passw0rd1
...
phpbb_log
...
{target_ip}
...
2023-04-26 10:53:51
...
10:54:31
access.log
...
grep
{target_ip}
...
Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36
(KHTML, like Gecko) Chrome/{target_ip} Safari/537.36
...
{target_ip}
phpbb_log
...
2023-04-26 11:01:38
34707

### analysis: 3. What is the

of the malicious post that the contractor made?

**Expected:** post_id
9

### analysis: 5. When did the contractor log into the forum as the administrator?

Format YYYY-MM-DD HH:MM:SS UTC

**Expected:** 2023-04-26 10:53:12

### analysis: 8. What time did the contractor add themselves to the Administrator group?

Format YYYY-MM-DD HH:MM:SS UTC

**Expected:** 2023-04-26 10:53:51

### analysis: 10. What was the size in bytes of the database backup as stated by

?

**Expected:** access.log
34707

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Sherlocks/DFIR/bumblebee/Bumblebee_writeup.pdf`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/DFIR/bumblebee/Bumblebee_writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

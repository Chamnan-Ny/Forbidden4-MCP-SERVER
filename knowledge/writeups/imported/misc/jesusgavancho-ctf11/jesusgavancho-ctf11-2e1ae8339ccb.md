# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-61B256E2B215DDE7`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Postman/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Postman/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF 11
**Difficulty:** 

## Description

1,Recon port scan 22/tcp sshOpenSSH 7.6p1 Ubuntu 4ubuntu0.3 80/tcp http Apache httpd 2.4.29 6379/tcp redis Redis key-value store 4.0.9 10000/tcp http MiniServ 1.910 (Webmin httpd) Check the services: When we check them, it would redirect to file console: But I can not find anything useful for us. port 10000 http: This service for us, we have known its version MiniServ 1.910 (Webmin httpd) We need to put this hostname into our hosts file. Then we get a login page: We don't have any credits, so let's come to check the version of the service and find something exploitable. Webmin 1.910 - 'Package Updates' Remote Command Execution (Metasploit) From the exploit-db, but it seems need the valid credit. The fact that that command works indicates that directory exists, and which suggests this is a home directory for this user. Now I can get a shell with SSH. There is only one user Matt but we don

## Concept

1,Recon port scan 22/tcp sshOpenSSH 7.6p1 Ubuntu 4ubuntu0.3 80/tcp http Apache httpd 2.4.29 6379/tcp redis Redis key-value store 4.0.9 10000/tcp http MiniServ 1.910 (Webmin httpd) Check the services: When we check them, it would redirect to file console: But I can not find anything useful for us. port 10000 http: This service for us, we have known its version MiniServ 1.910 (Webmin httpd) We need to put this hostname into our hosts file. Then we get a login page: We don't have any credits, so let's come to check the version of the service and find something exploitable. Webmin 1.910 - 'Package Updates' Remote Command Execution (Metasploit) From the exploit-db, but it seems need the valid credit. The fact that that command works indicates that directory exists, and which suggests this is a home directory for this user. Now I can get a shell with SSH. There is only one user Matt but we don

## Objective

Reproduce the documented solution for Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

burpsuite, netcat, python, strings, file, john, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** There are only a few useful urls for us.
/css /images /js /upload

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Redis is an open-source, in-memory data structure store, primarily used as a database, cache, and message broker. It supports various data structures such as strings, hashes, lists, sets, and sorted sets, among others. Redis is known for its high performance and supports operations like automatic persistence, replication, and clustering.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
I can interact with Redis just using nc. I can run keys to list the current keys:
nc {target_ip} 6379 
keys *
*0

This redis instance has nothing in it. I can add something:
{target_ip}:6379> keys *
(empty array)
{target_ip}:6379> incr wither
(integer) 1
{target_ip}:6379> keys *
1) "wither"

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Since I can write to redis, I basically have almost arbitrary write on the file system as the user redis is running as by writing the database to a file with the save command. The reason it’s “almost arbitrary” is because I can’t cleanly write a file, but rather, I can write my content with junk on either side. But there are many file-based attacks on Linux that are robust to the extra junk. For example, writing an SSH key. sshd will ignore the junk lines, and process lines that have a public key in the authorized_keys file.

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
{target_ip}:6379> config get dir
1) "dir"
2) "/var/lib/redis"

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
{target_ip}:6379> config set dir ./.ssh
OK
{target_ip}:6379> config get dir
1) "dir"
2) "/var/lib/redis/.ssh"

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Postman/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Postman/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

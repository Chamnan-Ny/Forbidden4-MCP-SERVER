---
id: challenge-tryhackme-tryhack3m-sch3ma-d3mon-write-up-12e6d9
name: TryHackMe | TryHack3M: Sch3Ma D3Mon | Write-Up
description: > Source: https://blog.michweb.de/2024/05/30/tryhackme-tryhack3m-sch3ma-d3mon-write-up/ May 30, 2024 The _TryHack3M: Sch3Ma D3Mon_ room hosted by TryHackMe challenges to investigate a malware marketplace. More details can be found here: <https://tryhackme.com/r/room/sch3mad3mon> I used a Kali Linux VM in VirtualBox and connected to the TryHackMe machine via OpenVPN. * * * Table of Contents Toggle
category: web
triggers: [tryhackme tryhack3m sch3ma d3mon write-up, web, tryhackme, tryhack3m, sch3ma, d3mon, write-up]
tools: [curl]
artifacts: [.log, .so, .txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-1c7df7b66d79
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe | TryHack3M: Sch3Ma D3Mon | Write-Up

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-1c7df7b66d79.json` (`TECH-A4EF66E18C4C60E4`)
**Source validation:** `imported`

## When to use

- TryHackMe | TryHack3M: Sch3Ma D3Mon | Write-Up
- web

## Steps

### 1. A Public Computer with a VPN

> After weeks of meticulous observation and planning, we pinpointed the public computer that the suspect uses to access their website. The computer is located in a quiet corner of the local library. Although the computer has a warning sign that **all computer activity is monitored** , the suspect doesn’t seem to care. They only check for installed key loggers before establishing a VPN connection and logging in to their criminal marketplace. This time, we were ready: > > * We have set the browser to log the session’s TLS keys; this logging was achieved by adding an extra option to the browser shortcut. Executing `chromium --ssl-key-log-file=~/ssl-key.log` dumps the TLS keys to the `ssl-key.lo

**Expected:** Section objective confirmed.

### 2. Connected Tables

> Click on the **Start Machine** button to start the marketplace lab. Give it a few minutes to boot before accessing it via http://10.10.226.39:8000. The credentials you found in the previous task should give you access. > > So far, we have obtained the login credentials and successfully logged in to the marketplace. It is time to check for any vulnerabilities, granting us more access. We will focus on SQL injection (SQLi) vulnerabilities. This task briefly covers relational databases, tables, query language, and SQL injection vulnerabilities. This knowledge will be handy for the second stage of our attack, i.e., Task 3. If you are familiar with SQL and SQLi, you can skip this task. > > **RD

**Expected:** Section objective confirmed.

### 3. Unlisted

> Now that you have access to the product page, you’ve taken some time to investigate any possible vulnerabilities in the application. You go through your toolkit until you begin to test if the application is vulnerable to SQL injection. You do this by searching for `'`; when you do this search, you see the following error: > > This error implies that the database interpreted your string, making the application vulnerable to an SQL injection attack. But what can you do with this vulnerability? > > Given this is a search query bar, you begin to think it’s likely that this search function runs some kind of a `SELECT` query. Considering this, It springs to mind that you can use a `UNION SELECT`

**Expected:** Section objective confirmed.

### 4. From DB to OS

> It is possible to execute shell commands within SQL queries. (In this particular case of MySQL, `lib_mysqludf_sys.so` provides this functionality, and it is loaded and enabled.) As we can embed shell commands within innocuous SQL queries, consider the following examples: > > > SELECT sys_eval('whoami'); > SELECT sys_exec ('touch /var/lib/mysql/test.txt'); > SELECT sys_exec ('echo "hello" > /var/lib/mysql/test.txt'); > SELECT sys_exec ('cat /etc/passwd > /var/lib/mysql/test2.txt'); > > If you were to run `mysql -p database_name` on the database server’s shell, you can try executing all of the above. An example is shown below: > > > mysql> SELECT sys_eval('whoami'); > +----------------------

**Expected:** Section objective confirmed.

### 5. Finding a Needle in a Malwarestack

> Now that you’ve breached the OS, it’s time to take a look around! After some snooping, you see a directory full of receipts in the `/home` directory. This could contain critical information which you can use to thwart this group’s efforts. Oh dear! It appears these receipts are all encrypted or password-protected. You can recall this group using buyers’ Bitcoin addresses in the past to encrypt secrets. They may have done the same thing here, but where can you find this information? > > You recall that you can query information regarding a database and its schema instead of querying a table, querying (for example) `information_schema.columns where table_schema=database()`. From here, you ca

**Expected:** Section objective confirmed.

### 6. Operation Defang

> Now that we know which malware is the most widely purchased in this store, we can execute our plan to disrupt its damaging effects by modifying the code, effectively “defanging” it. > > This ensures that the malware runs without causing actual damage, thus maintaining the illusion of regular operation for the purchasers of this malware. The longer they believe that the malware they purchased works normally, the less chance our modifications will be discovered. > > Explore the directory of our target malware. Something there could hint at how to disable its damaging effects. So I investigated the location of the malware by first listing all files and directories there and printing the _read

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

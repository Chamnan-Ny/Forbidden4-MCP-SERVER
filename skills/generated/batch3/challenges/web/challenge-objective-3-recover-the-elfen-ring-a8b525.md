---
id: challenge-objective-3-recover-the-elfen-ring-a8b525
name: OBJECTIVE 3 - Recover the Elfen Ring
description: Exploit a CI/CD pipeline. Get hints for this challenge from Tinsel Upatree in the Elfen Ring.
category: web
triggers: [objective 3 - recover the elfen ring, general, sans holiday hack challenge 2022, objective, recover, elfen, ring]
tools: [curl, file, git]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2022-7a6f37f39bd0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 3 - Recover the Elfen Ring

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2022-7a6f37f39bd0.json` (`TECH-02154A311CA9B3EE`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 3 - Recover the Elfen Ring
- general
- SANS Holiday Hack Challenge 2022

## Steps

### 1. PROCEDURE :

First things first – let’s clone into the git repository that Tinsel Upatree told us about: Tinsel Upatree conveniently tells us that; “WHOOPS” - at some point he committed something to git by mistake. Having already completed the Trufflehog Search Objective, I immediately thought to bring up the git logs to see what commits have been made to the project. So, let’s have a look at what it contains: We can now use the information we have to create the necessary id_rsa files and hopefully be able t

```bash
git clone http://gitlab.flag.net.internal/rings-of-powder/wordpress.flag.net.internal.git
cd wordpress.flag.net.internal
```

**Expected:** ### Contents of id_rsa.pub: ### ... Now we can finally test to see if we can ssh correctly: ... Next, we can impersonate knee-oh by setting his username and email address: ... Now we can create a simple php script for **Remote Code execution (RCE)**, commit it and push it to the live server. ... Checking out the logs we can confirm that it looks as if knee-oh pushed the file to the server: ... We get a reply from the webserver letting us know that our username is `www-data`. Similarly, we can br

### 2. PROCEDURE : (command 2)

First things first – let’s clone into the git repository that Tinsel Upatree told us about: Tinsel Upatree conveniently tells us that; “WHOOPS” - at some point he committed something to git by mistake. Having already completed the Trufflehog Search Objective, I immediately thought to bring up the git logs to see what commits have been made to the project. So, let’s have a look at what it contains: We can now use the information we have to create the necessary id_rsa files and hopefully be able t

```bash
git log
```

**Expected:** ### Contents of id_rsa.pub: ### ... Now we can finally test to see if we can ssh correctly: ... Next, we can impersonate knee-oh by setting his username and email address: ... Now we can create a simple php script for **Remote Code execution (RCE)**, commit it and push it to the live server. ... Checking out the logs we can confirm that it looks as if knee-oh pushed the file to the server: ... We get a reply from the webserver letting us know that our username is `www-data`. Similarly, we can br

### 3. PROCEDURE : (command 3)

First things first – let’s clone into the git repository that Tinsel Upatree told us about: Tinsel Upatree conveniently tells us that; “WHOOPS” - at some point he committed something to git by mistake. Having already completed the Trufflehog Search Objective, I immediately thought to bring up the git logs to see what commits have been made to the project. So, let’s have a look at what it contains: We can now use the information we have to create the necessary id_rsa files and hopefully be able t

```bash
git show e19f653bde9ea3de6af21a587e41e7a909db1ca5
```

**Expected:** ### Contents of id_rsa.pub: ### ... Now we can finally test to see if we can ssh correctly: ... Next, we can impersonate knee-oh by setting his username and email address: ... Now we can create a simple php script for **Remote Code execution (RCE)**, commit it and push it to the live server. ... Checking out the logs we can confirm that it looks as if knee-oh pushed the file to the server: ... We get a reply from the webserver letting us know that our username is `www-data`. Similarly, we can br

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

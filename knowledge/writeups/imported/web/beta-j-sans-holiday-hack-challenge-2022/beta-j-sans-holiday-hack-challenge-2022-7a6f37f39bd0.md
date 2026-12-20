# OBJECTIVE 3 - Recover the Elfen Ring

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-02154A311CA9B3EE`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2022
> Original path: OBJECTIVE 3 - Recover the Elfen Ring/OBJECTIVE_3C-Jolly_CI-CD.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2022/blob/1eb9a8a538585b40527f5a3646aab6b6a6a3e079/OBJECTIVE%203%20-%20Recover%20the%20Elfen%20Ring/OBJECTIVE_3C-Jolly_CI-CD.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2022
**Difficulty:** 

## Description

Exploit a CI/CD pipeline. Get hints for this challenge from Tinsel Upatree in the Elfen Ring.

## Concept

Exploit a CI/CD pipeline. Get hints for this challenge from Tinsel Upatree in the Elfen Ring.

## Objective

Reproduce the documented solution for OBJECTIVE 3 - Recover the Elfen Ring and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- PROCEDURE : (command 3)

## Tools

curl, file, git

## Phases

### analysis: PROCEDURE :

First things first – let’s clone into the git repository that Tinsel Upatree told us about: Tinsel Upatree conveniently tells us that; “WHOOPS” - at some point he committed something to git by mistake. Having already completed the Trufflehog Search Objective, I immediately thought to bring up the git logs to see what commits have been made to the project. So, let’s have a look at what it contains: We can now use the information we have to create the necessary id_rsa files and hopefully be able t

```bash
git clone http://gitlab.flag.net.internal/rings-of-powder/wordpress.flag.net.internal.git
cd wordpress.flag.net.internal
```

**Expected:** ### Contents of id_rsa.pub: ###
...
Now we can finally test to see if we can ssh correctly:
...
Next, we can impersonate knee-oh by setting his username and email address:
...
Now we can create a simple php script for **Remote Code execution (RCE)**, commit it and push it to the live server.
...
Checking out the logs we can confirm that it looks as if knee-oh pushed the file to the server:
...
We get a reply from the webserver letting us know that our username is `www-data`.  Similarly, we can browse around the webserver using the `ls` command as follows to look at the root directory:
...
Here we can see a file called `flag.txt` which we can look into by using `cat` in a similar fashion:
...
And there it is - the file contains the Elfen ring and our flag!

### analysis: PROCEDURE : (command 2)

First things first – let’s clone into the git repository that Tinsel Upatree told us about: Tinsel Upatree conveniently tells us that; “WHOOPS” - at some point he committed something to git by mistake. Having already completed the Trufflehog Search Objective, I immediately thought to bring up the git logs to see what commits have been made to the project. So, let’s have a look at what it contains: We can now use the information we have to create the necessary id_rsa files and hopefully be able t

```bash
git log
```

**Expected:** ### Contents of id_rsa.pub: ###
...
Now we can finally test to see if we can ssh correctly:
...
Next, we can impersonate knee-oh by setting his username and email address:
...
Now we can create a simple php script for **Remote Code execution (RCE)**, commit it and push it to the live server.
...
Checking out the logs we can confirm that it looks as if knee-oh pushed the file to the server:
...
We get a reply from the webserver letting us know that our username is `www-data`.  Similarly, we can browse around the webserver using the `ls` command as follows to look at the root directory:
...
Here we can see a file called `flag.txt` which we can look into by using `cat` in a similar fashion:
...
And there it is - the file contains the Elfen ring and our flag!

### analysis: PROCEDURE : (command 3)

First things first – let’s clone into the git repository that Tinsel Upatree told us about: Tinsel Upatree conveniently tells us that; “WHOOPS” - at some point he committed something to git by mistake. Having already completed the Trufflehog Search Objective, I immediately thought to bring up the git logs to see what commits have been made to the project. So, let’s have a look at what it contains: We can now use the information we have to create the necessary id_rsa files and hopefully be able t

```bash
git show e19f653bde9ea3de6af21a587e41e7a909db1ca5
```

**Expected:** ### Contents of id_rsa.pub: ###
...
Now we can finally test to see if we can ssh correctly:
...
Next, we can impersonate knee-oh by setting his username and email address:
...
Now we can create a simple php script for **Remote Code execution (RCE)**, commit it and push it to the live server.
...
Checking out the logs we can confirm that it looks as if knee-oh pushed the file to the server:
...
We get a reply from the webserver letting us know that our username is `www-data`.  Similarly, we can browse around the webserver using the `ls` command as follows to look at the root directory:
...
Here we can see a file called `flag.txt` which we can look into by using `cat` in a similar fashion:
...
And there it is - the file contains the Elfen ring and our flag!

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2022`
- Path: `OBJECTIVE 3 - Recover the Elfen Ring/OBJECTIVE_3C-Jolly_CI-CD.md`
- Commit: `1eb9a8a538585b40527f5a3646aab6b6a6a3e079`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2022/blob/1eb9a8a538585b40527f5a3646aab6b6a6a3e079/OBJECTIVE%203%20-%20Recover%20the%20Elfen%20Ring/OBJECTIVE_3C-Jolly_CI-CD.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

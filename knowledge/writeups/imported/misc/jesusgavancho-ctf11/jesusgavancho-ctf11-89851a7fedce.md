# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE365784B8FA670D`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Sense/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Sense/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

1, Recon page check The page is a pfsense login screen: Directory Brute Force: Nothing useful here. Anything of size 453 is a redirect to the login page. Then we can successfully login And also, I can also get the version of pfsense is 2.1.3-RELEASE(amd64) Then just search about that, we can find pfSense < 2.1.4 - 'status_rrd_graph_img.php' Command Injection Or just use msf to get shell.

## Concept

1, Recon page check The page is a pfsense login screen: Directory Brute Force: Nothing useful here. Anything of size 453 is a redirect to the login page. Then we can successfully login And also, I can also get the version of pfsense is 2.1.3-RELEASE(amd64) Then just search about that, we can find pfSense < 2.1.4 - 'status_rrd_graph_img.php' Command Injection Or just use msf to get shell.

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

gobuster

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT    STATE SERVICE  VERSION
80/tcp  open  http     lighttpd 1.4.35
|_http-title: Did not follow redirect to https://{target_ip}/
|_http-server-header: lighttpd/1.4.35
443/tcp open  ssl/http lighttpd 1.4.35
|_http-server-header: lighttpd/1.4.35
|_ssl-date: TLS randomness does not represent time
| ssl-cert: Subject: commonName=Common Name (eg, YOUR name)/organizationName=CompanyName/stateOrProvinceName=Somewhere/countryName=US
| Not valid before: 2017-10-14T19:21:35
|_Not valid after:  2023-04-06T19:21:35
|_http-title: Login

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** root@kali# gobuster -u https://{target_ip}/ -w /usr/share/wordlists/dirbuster/directory-list-lowercase-2.3-medium.txt -k

Gobuster v1.4.1              OJ Reeves (@TheColonial)
=====================================================
=====================================================
[+] Mode         : dir
[+] Url/Domain   : https://{target_ip}/
[+] Threads      : 10
[+] Wordlist     : /usr/share/wordlists/dirbuster/directory-list-lowercase-2.3-medium.txt
[+] Status codes : 200,204,301,302,307
=====================================================
/themes (Status: 301)
/css (Status: 301)
/includes (Status: 301)
/javascript (Status: 301)
/classes (Status: 301)
/widgets (Status: 301)
/tree (Status: 301)
/shortcuts (Status: 301)
/installer (Status: 301)
/wizards (Status: 301)
/csrf (Status: 301)
/filebrowser (Status: 301)
=====================================================

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** dirbuster -u https://{target_ip} -t 20 -l /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -r sense-{target_ip}/dirbuster_dir-med -e php,txt,html

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
####Support ticket###

Please create the following user

username: Rohit
password: <REDACTED_SECRET> defaults (Username: admin, Password: <REDACTED_SECRET>

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Sense/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Sense/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

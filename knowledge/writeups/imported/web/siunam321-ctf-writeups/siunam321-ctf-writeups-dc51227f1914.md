# Internal Penetration Testing Report

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8B36DACFC432E43`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/Internal/report.pdf
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Internal/report.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** 

## Description

I was tasked with performing an internal penetration test towards the virtual environment that the client has provided. An internal penetration test is a dedicated attack against internally connected systems. The focus of this test is to perform attacks, similar to those of a hacker and attempt to infiltrate the client’s virtual environment. My overall objective was to evaluate the network, identify systems, and exploit flaws while reporting the findings back to the client. When performing the internal, external, and web app penetration test, there were several alarming vulnerabilities that were identified on the client’s virtual environment. When performing the attacks, I was able to gain access to the client’s provided virtual environment machine, primarily due to outdated patches and poor security configurations. During the testing, I had administrative level access to the system. All

## Concept

I was tasked with performing an internal penetration test towards the virtual environment that the client has provided. An internal penetration test is a dedicated attack against internally connected systems. The focus of this test is to perform attacks, similar to those of a hacker and attempt to infiltrate the client’s virtual environment. My overall objective was to evaluate the network, identify systems, and exploit flaws while reporting the findings back to the client. When performing the internal, external, and web app penetration test, there were several alarming vulnerabilities that were identified on the client’s virtual environment. When performing the attacks, I was able to gain access to the client’s provided virtual environment machine, primarily due to outdated patches and poor security configurations. During the testing, I had administrative level access to the system. All

## Objective

1

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.1 Information Gathering
- TCP
- 3.3 HTTP on Port 80
- {target_ip} Initial Foothold

## Tools

gobuster, curl, netcat, socat, file, hydra, docker

## Phases

### recon: 3.1 Information Gathering

The information gathering portion of a penetration test focuses on identifying the scope of the pen- etration test. During this penetration test, I was tasked with exploiting the client’s provided virtual environment. The specific IP addresse was: .

**Expected:** {target_ip}

### analysis: TCP

Modify my hosts file to reflect : Rustscan Result: siunam 4 Internal Penetration Testing Report 2022-08-21

**Expected:** internal.thm

### analysis: 3.3 HTTP on Port 80

In web application, I always start with enumerating hidden directory via : Found , and directory via . siunam 5 Internal Penetration Testing Report 2022-08-21 In the directory, I found that this web server is using CMS(Content Management WordPress System). WordPress Enumeration: I will enumerate the WordPress site via : Found 1 user: . Brute forcing WordPress login page: Found user credentials: Username:admin Password:<REDACTED_SECRET> Vulnerability Explanation: User admin has a weak password that is easi

```bash
gobuster
```

**Expected:** /blog/
/phpmyadmin/
/wordpress/
gobuster
...
/blog/
...
wpscan
...
admin
...
admin

### exploitation: {target_ip} Initial Foothold

Since I have WordPress credentials, I can now login to as administrator privilege on WordPress: siunam 7 Internal Penetration Testing Report 2022-08-21 WordPress reverse shell: Since I have administrator privilege on WordPress, I can modify a theme’s template to gain an initial foothold on the client’s machine: First, go to “Appearance” -> “Theme Editor”, choose one of the templates, then change the PHP content to PHP reverse shell: Then, setup a listener and trigger the PHP reverse shell via :

```bash
nc
curl
```

**Expected:** admin
http://internal.thm/blog/wp-
...
login.php
...
admin
...
socat

### analysis: {target_ip}.1 www-data to aubreanna

contains MySQL credentials: siunam 10 Internal Penetration Testing Report 2022-08-21 MySQL: Found MySQL credentials in : Username:wordpress Password:<REDACTED_SECRET> By enumerating the system manaully, I found there is a file that saves user ’s credentials: siunam 11 Internal Penetration Testing Report 2022-08-21 Username:aubreanna Password:<REDACTED_SECRET> We now can Switch User to : Vulnerability Explanation: Saved critical file insecurely, this could allow attackers to escalate their privilege fur

**Expected:** /var/www/html/wordpress/wp-config.php
...
aubreanna
...
aubreanna

### analysis: {target_ip}.2 aubreanna to root

, and it said is running on port 8080 in localhost. We can confirm that by issuing command . Local Port Forwarding: In order to successfully communicate to the service, I will use to do local port forwarding. First, transfer the binary to the target machine: Then, do local port forwarding via : siunam 13 Internal Penetration Testing Report 2022-08-21 This allows me to communicate to the service via localhost port 8081 on my attacker ma- chine: Jenkins: Now, I will try to brute force the login pa

```bash
nc
```

**Expected:** aubreanna
...
jenkins.txt
Jenkins
...
netstat
...
Jenkins
chisel
...
chisel
...
chisel
...
Jenkins
...
hydra
...
admin
...
Jenkins
...
Jenkins
...
Groovy
...
admin
Jenkins
...
Jenkins
...
Jenkins
...
note.txt
/opt
root
...
root
internal
...
root

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/Internal/report.pdf`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Internal/report.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# CTF-Writeup: Blogger: 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB7E3D6A6755D93A`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/blogger1_writeup.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/blogger1_writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** Unknown
**Difficulty:** 

## Description

First, I performed an ARP scan before running the new VM: I then started the VM, and re-ran the ARP scan and identified the target IP in my case as ‘{target_ip}’:

## Concept

The vulnerability allowed for file uploads via the comment section. If you take a look at any post on the assets/fonts/blog/ page, you can find a comment section where we are able to upload an image. The image upload is how we upload the reverse shell payload: To exploit this, I am simply going to use a php reverse shell located at /usr/share/webshell/php/php-reverse-shell.php. Make sure to modify the payload for your machine: To bypass the file upload restrictions, I added a GIF file header to the payload and saved it as ‘php-reverse-shell.php.png’: Now open up burp suite and turn on interceptor, then upload the payload as an image: Now remove the .png file extension like seen below: Once y

## Objective

Reproduce the documented solution for CTF-Writeup: Blogger: 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Enumeration:

## Tools

nmap, gobuster, burpsuite, netcat, python, file

## Phases

### enumeration: 2. Enumeration:

First, I conducted an aggressive Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Although aggressive scans aren’t advisable in real-world scenario due to the amount of noise it generates, they are useful in CTFs for thorough enumeration. Here is the Nmap command that was used: Scan results: Ports: 22 (SSH) and 80 (HTTP)

**Expected:** o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/blogger1_writeup.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/blogger1_writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

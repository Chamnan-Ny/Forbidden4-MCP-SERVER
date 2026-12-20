# Picnicnic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AD6811C65D996FA9`
> Repository: xnomas/NetOn-Writeups-2021
> Original path: Picnicnic/README.md
> Source: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Picnicnic/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

So, hit Ctrl+Shift+I and navigate to the Network tab (red). Then pres Ctrl+R to refresh the page and receive all request and response headers again (this includes cookies). Click on the first item you seee, in my case the IP of the webserver (green). On the right you should see a headers tab open and as you can see, there is another part of the flag (yellow). I read through the whole items list and saw no more, so I tried refreshing the page, and sure enough a different response from the server again! Here is the base64 TkVUT057MHVyX2MwMGtpZVNfNHJlXzR3ZXMwbWUhfQ==

## Concept

So, hit Ctrl+Shift+I and navigate to the Network tab (red). Then pres Ctrl+R to refresh the page and receive all request and response headers again (this includes cookies). Click on the first item you seee, in my case the IP of the webserver (green). On the right you should see a headers tab open and as you can see, there is another part of the flag (yellow). I read through the whole items list and saw no more, so I tried refreshing the page, and sure enough a different response from the server again! Here is the base64 TkVUT057MHVyX2MwMGtpZVNfNHJlXzR3ZXMwbWUhfQ==

## Objective

Reproduce the documented solution for Picnicnic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Web
- Inspecting headers
- Inspecting headers (command 2)
- Inspecting headers (command 3)

## Tools

burpsuite, python

## Phases

### analysis: Web

Again, before opening I ran webctf:

Documented artifact:
NETON{0u

**Expected:** webctf http://{target_ip}:8001/

=============
COMMENTS
=============

[+] 1 :   Uuuuummmmmmmmmmmmmmmmm :^)

=============
SCRIPTS
=============

=============
IMAGES
=============

sources:
--------
[+] 1 : static/cookie1.jpg
[+] 2 : static/cookie2.jpg
[+] 3 : static/cookie3.jpg
[+] 4 : static/cookie4.jpg

alts:
-----
[+] 1 : No alt
[+] 2 : No alt
[+] 3 : No alt
[+] 4 : No alt

===================
INTERESTING HEADERS
===================

Set-Cookie : flag=TkVUT057MHV; Path=/
Server : Werkzeug/1.0.1 Python/3.6.13

### analysis: Inspecting headers

So, hit Ctrl+Shift+I and navigate to the Network tab (red). Then pres Ctrl+R to refresh the page and receive all request and response headers again (this includes cookies). Click on the first item you seee, in my case the IP of the webserver (green). On the right you should see a headers tab open and as you can see, there is another part of the flag (yellow). I read through the whole items list and saw no more, so I tried refreshing the page, and sure enough a different response from the server

Documented artifact:
NETON{0ur_c00kie

### analysis: Inspecting headers (command 2)

So, hit Ctrl+Shift+I and navigate to the Network tab (red). Then pres Ctrl+R to refresh the page and receive all request and response headers again (this includes cookies). Click on the first item you seee, in my case the IP of the webserver (green). On the right you should see a headers tab open and as you can see, there is another part of the flag (yellow). I read through the whole items list and saw no more, so I tried refreshing the page, and sure enough a different response from the server

Documented artifact:
NETON{0ur_c00kieS_4re_4w

### analysis: Inspecting headers (command 3)

So, hit Ctrl+Shift+I and navigate to the Network tab (red). Then pres Ctrl+R to refresh the page and receive all request and response headers again (this includes cookies). Click on the first item you seee, in my case the IP of the webserver (green). On the right you should see a headers tab open and as you can see, there is another part of the flag (yellow). I read through the whole items list and saw no more, so I tried refreshing the page, and sure enough a different response from the server

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `xnomas/NetOn-Writeups-2021`
- Path: `Picnicnic/README.md`
- Commit: `705698f7cd29dcca0bf8d37e8904754aac31d461`
- URL: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Picnicnic/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

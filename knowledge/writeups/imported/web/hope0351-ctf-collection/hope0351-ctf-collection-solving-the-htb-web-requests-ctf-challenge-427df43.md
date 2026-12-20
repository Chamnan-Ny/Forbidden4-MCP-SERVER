# Solving the HTB Web Requests CTF Challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F69D48E48219F09`
> Repository: Hope0351/CTF-collection
> Original path: 02-web/writeups/medium/solving-the-htb-web-requests-ctf-challenge-ae22e898c77c.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/02-web/writeups/medium/solving-the-htb-web-requests-ctf-challenge-ae22e898c77c.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The HTB Web Requests CTF challenge consists of several tasks that involve interacting with a web server using cURL and browser devtools. Let’s dive into each task and explore how to solve them.

## Concept

Reproduce the documented solution for Solving the HTB Web Requests CTF Challenge and recover the flag.

## Objective

Reproduce the documented solution for Solving the HTB Web Requests CTF Challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/7 snippets parsed; none executed.

## Indicators

- Task 1: Downloading a File
- Task 2: Identifying the HTTP Method
- Task 3: Extracting Server Information
- Task 4: Analyzing Network Requests

## Tools

curl, file

## Phases

### analysis: Task 1: Downloading a File

The first task requires us to download a file returned by the /download.php endpoint on the server. We can achieve this using the cURL command: The command will retrieve the file, and the flag can be found within the downloaded content: .

```bash
curl {target_ip}:30029/download.php
```

**Expected:** returned by the /download.

### analysis: Task 2: Identifying the HTTP Method

The second task involves intercepting a request and determining the HTTP method used. By executing the following cURL command, we can inspect the request and its response headers: From the response headers, we can observe that the HTTP method used for the request is GET.

```bash
curl {target_ip}:30029 -v
* Trying {target_ip}:30029...
* Connected to {target_ip} ({target_ip}) port 30029 (#0)
GET / HTTP/1.1
Host: {target_ip}:30029
User-Agent: curl/7.88.1
Accept: */*
>

Blank Page

This page is intentionally left blank.

Using cURL should be enough.

* Connection #0 to host {target_ip} left intact
```

### exfiltration: Task 3: Extracting Server Information

In order to complete the third assignment, we must determine the server’s Apache version by looking at the response headers. By making a GET call to the server and looking at the return headers, we can do this. The cURL command below retrieves the headers: Among the response headers, we find the server information: Server: Apache/2.4.41 (Ubuntu). The Apache version is 2.4.41.

```bash
curl {target_ip}:31621 -I
HTTP/1.1 200 OK
Date: Fri, 07 Jul 2023 11:55:06 GMT
Server: Apache/2.4.41 (Ubuntu)
Last-Modified: Mon, 16 Jan 2023 14:12:19 GMT
ETag: "c83-5f2622bcb16c0"
Accept-Ranges: bytes
Content-Length: 3203
Vary: Accept-Encoding
Content-Type: text/html
```

**Expected:** return headers, we can do this.

### analysis: Task 4: Analyzing Network Requests

The fourth task involves analyzing network requests made by a web page to find the request that retrieves the flag. By inspecting the network tab in the browser’s developer tools, we can identify the request we are interested in. The cURL command below retrieves the relevant information: Among the response headers, we find the URL of the flag request: http://{target_ip}:31621/flag_327a6c4304ad5938eaf0efb6cc3e53dc.txt. The flag can be found within the file: .

Documented artifact:
## Get Ahmet Talha Şen’s stories in your inbox

Join Medium for free to get updates from this writer.

Remember me for faster sign in
curl {target_ip}:31621 -v
* Trying {target_ip}:31621...
* Connected to {target_ip} ({target_ip}) port 31621 (#0)
> GET / HTTP/1.1
> Host: {target_ip}:31621
> User-Agent: curl/7.88.1
> Accept: */*
>

Recommended Modules

<di

### analysis: Task 5: Troubleshooting Broken Functionality

The fifth task involves troubleshooting broken functionality to obtain the flag. By observing the search request made by the broken feature, we can mimic the request using cURL to search for the flag. The following cURL command performs the search:

```bash
curl 'http://{target_ip}:30190/search.php?search=flag' -H 'Authorization: Basic YWRtaW46YWRtaW4=' -v
* Trying {target_ip}:30190...
* Connected to {target_ip} ({target_ip}) port 30190 (#0)
GET /search.php?search=flag HTTP/1.1
Host: {target_ip}:30190
User-Agent: curl/7.88.1
Accept: */*
Authorization: Basic YWRtaW46YWRtaW4=
>

* Connection #0 to host {target_ip} left intactThe response contains the flag: flag: .
```

### analysis: Task 6: Leveraging Session Cookies

The sixth task requires obtaining a session cookie through a valid login and then using that cookie to search for the flag through a JSON POST request to /search.php. First, we need to retrieve the session cookie by visiting the login page. The following cURL command retrieves the cookie: Once we have the cookie, we can use it in the subsequent request to search for the flag. The following cURL command performs the search using the session cookie: The response returns the flag: ["flag: <REDACTED_FLAG>

```bash
curl http://{target_ip}:32576/ -v
* Trying {target_ip}:32576...
* Connected to {target_ip} ({target_ip}) port 32576 (#0)
GET / HTTP/1.1
Host: {target_ip}:32576
User-Agent: curl/7.88.1
Accept: */*
>

City Search

Login

Login

* Connection #0 to host {target_ip} left intact
```

**Expected:** returns the flag: ["flag: "].

### analysis: Task 6: Leveraging Session Cookies (command 2)

The sixth task requires obtaining a session cookie through a valid login and then using that cookie to search for the flag through a JSON POST request to /search.php. First, we need to retrieve the session cookie by visiting the login page. The following cURL command retrieves the cookie: Once we have the cookie, we can use it in the subsequent request to search for the flag. The following cURL command performs the search using the session cookie: The response returns the flag: ["flag: <REDACTED_FLAG>

```bash
curl -X POST -d '{"search":"flag"}' -b 'PHPSESSID=euvqgluu4mtasdeiachd0dufui' -H 'Content-Type: application/json'
```

**Expected:** returns the flag: ["flag: "].

### analysis: Task 7: Manipulating Data through API Requests

The final task involves manipulating data through API requests to retrieve the flag. We need to update a city’s name to “flag,” delete another city, and then search for the city named “flag” to obtain the flag. The following cURL commands perform the required operations: The response of the last request provides the flag: .

```bash
curl -X PUT  -d '{"city_name":"flag"}' -H 'Content-Type: application/json'
curl -X DELETE ''
curl -X GET
```

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `02-web/writeups/medium/solving-the-htb-web-requests-ctf-challenge-ae22e898c77c.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/02-web/writeups/medium/solving-the-htb-web-requests-ctf-challenge-ae22e898c77c.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

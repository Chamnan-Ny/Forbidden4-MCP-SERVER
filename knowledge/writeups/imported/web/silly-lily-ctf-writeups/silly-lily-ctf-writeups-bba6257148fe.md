# Curling

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4FAABF0763EA3C53`
> Repository: silly-lily/CTF-Writeups
> Original path: 2024_SANS_Holiday_Hack/Act1/Curling/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_SANS_Holiday_Hack/Act1/Curling/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** 2024 SANS Holiday Hack
**Difficulty:** 

## Description

Team up with Bow Ninecandle to send web requests from the command line using Curl, learning how to interact directly with web servers and retrieve information like a pro! Solved: Silver, Gold

## Concept

Reproduce the documented solution for Curling and recover the flag.

## Objective

Reproduce the documented solution for Curling and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 5/5 snippets parsed; none executed.

## Indicators

- Silver Solution
- Silver Solution (command 2)
- Silver Solution (command 3)
- Gold Solution

## Tools

curl, file

## Phases

### exploitation: Silver Solution

Challenge 1 Unlike the defined standards of a curling sheet, embedded devices often have web servers on non-standard ports. Use curl to retrieve the web page on host "curlingfun" port 8080.* Challenge 2 Embedded devices often use self-signed certificates, where your browser will not trust the certificate presented. Use curl to retrieve the TLS-protected web page at https://curlingfun:9090/* Challenge 3 Working with APIs and embedded devices often requires making HTTP POST requests. Use curl to s

```bash
curl http://curlingfun:8080
```

**Expected:** returned by a request to https://curlingfun:9090/* Challenge 6 Working with APIs and embedded devices sometimes requires working with custom HTTP headers.

### exploitation: Silver Solution (command 2)

Challenge 1 Unlike the defined standards of a curling sheet, embedded devices often have web servers on non-standard ports. Use curl to retrieve the web page on host "curlingfun" port 8080.* Challenge 2 Embedded devices often use self-signed certificates, where your browser will not trust the certificate presented. Use curl to retrieve the TLS-protected web page at https://curlingfun:9090/* Challenge 3 Working with APIs and embedded devices often requires making HTTP POST requests. Use curl to s

```bash
curl --insecure https://curlingfun:9090
```

**Expected:** returned by a request to https://curlingfun:9090/* Challenge 6 Working with APIs and embedded devices sometimes requires working with custom HTTP headers.

### exploitation: Silver Solution (command 3)

Challenge 1 Unlike the defined standards of a curling sheet, embedded devices often have web servers on non-standard ports. Use curl to retrieve the web page on host "curlingfun" port 8080.* Challenge 2 Embedded devices often use self-signed certificates, where your browser will not trust the certificate presented. Use curl to retrieve the TLS-protected web page at https://curlingfun:9090/* Challenge 3 Working with APIs and embedded devices often requires making HTTP POST requests. Use curl to s

```bash
curl --insecure -X POST --data "skip=alabaster" https://curlingfun:9090
```

**Expected:** returned by a request to https://curlingfun:9090/* Challenge 6 Working with APIs and embedded devices sometimes requires working with custom HTTP headers.

### exploitation: Gold Solution

In the home directory of the terminal, there is a file HARD-MODE.txt. We can use the cat command to view its contents: Command 1 We use curl to craft a request meeting the above requirements: Command 2 Excellent! Now, use curl to access this URL: https://curlingfun:9090/../../etc/button* Command 3 Great! Finally, use curl to access the page that this URL redirects to: https://curlingfun:9090/GoodSportsmanship* We use the IL flag to get the HTTP 301 Redirect Response: We look at the Location head

Documented artifact:
Prefer to skip ahead without guidance? Use curl to craft a request meeting these requirements:

- HTTP POST request to https://curlingfun:9090/
- Parameter "skip" set to "bow"**
- Cookie "end" set to "10"**
- Header "Hack" set to "12ft"**

### exploitation: Gold Solution (command 2)

In the home directory of the terminal, there is a file HARD-MODE.txt. We can use the cat command to view its contents: Command 1 We use curl to craft a request meeting the above requirements: Command 2 Excellent! Now, use curl to access this URL: https://curlingfun:9090/../../etc/button* Command 3 Great! Finally, use curl to access the page that this URL redirects to: https://curlingfun:9090/GoodSportsmanship* We use the IL flag to get the HTTP 301 Redirect Response: We look at the Location head

```bash
curl --insecure --header "Hack: 12ft" -b "end=10" --data "skip=bow" https://curlingfun:9090/
```

### exploitation: Gold Solution (command 3)

In the home directory of the terminal, there is a file HARD-MODE.txt. We can use the cat command to view its contents: Command 1 We use curl to craft a request meeting the above requirements: Command 2 Excellent! Now, use curl to access this URL: https://curlingfun:9090/../../etc/button* Command 3 Great! Finally, use curl to access the page that this URL redirects to: https://curlingfun:9090/GoodSportsmanship* We use the IL flag to get the HTTP 301 Redirect Response: We look at the Location head

```bash
curl --insecure https://curlingfun:9090/%2E%2E/%2E%2E/etc/button
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2024_SANS_Holiday_Hack/Act1/Curling/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_SANS_Holiday_Hack/Act1/Curling/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

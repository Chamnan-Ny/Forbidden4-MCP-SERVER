# urlcheck v1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2C48B1210F0310C4`
> Repository: pwning/public-writeup
> Original path: twctf2020/urlcheck_v1/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/urlcheck_v1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Twctf 2020
**Difficulty:** 

## Description

The challenge presents us with a URL and a tar file. The page on the URL has a text input and submit form, and at first glance looks like the way to submit an exploit for the challenge. Inside the tar archive, at the top level there are some files for configuring a Docker container. These seem to set up and run a Python Flask application that is accessible from the web on port 80. The only interesting part of the archive is the src/app.py file, which contains the code for the server that is running. This code makes a request to whatever IP/site you input (with some restrictions) and prints the output. The goal of the challenge is to access the /admin-status page from within the network via server-side request forgery. In particular, we have to bypass the following function that is responsible for filtering inputs and denying access to internal URLs: app.re_ip = re.compile('\A(\d+)\.(\d+)

## Concept

The challenge presents us with a URL and a tar file. The page on the URL has a text input and submit form, and at first glance looks like the way to submit an exploit for the challenge. Inside the tar archive, at the top level there are some files for configuring a Docker container. These seem to set up and run a Python Flask application that is accessible from the web on port 80. The only interesting part of the archive is the src/app.py file, which contains the code for the server that is running. This code makes a request to whatever IP/site you input (with some restrictions) and prints the output. The goal of the challenge is to access the /admin-status page from within the network via server-side request forgery. In particular, we have to bypass the following function that is responsible for filtering inputs and denying access to internal URLs: app.re_ip = re.compile('\A(\d+)\.(\d+)

## Objective

Reproduce the documented solution for urlcheck v1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** The key observation is that the regular expression
`\A(\d+)\.(\d+)\.(\d+)\.(\d+)\Z` allows unlimited digit character inputs, as
long as each parsed octet integer is not greater than 255. This means that it
is possible to precede the octets with one or more `0` characters.

When IP octets are preceded by `0`, the low-level `inet_addr` function parses
the octet in octal, rather than decimal. (More info on that
[here](https://superuser.com/a/857618/326864)) Thus, by using `0177` instead of
`127` as the first octet of our input IP, we can input a number that the Python
filtering function parses as `177`, which is valid, but which the underlying
network functions parse as `127`, allowing us to make requests to the local
server.

The final input to the text box was:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
This returned the flag `<REDACTED_FLAG>`.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2020/urlcheck_v1/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/urlcheck_v1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

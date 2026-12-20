# Web cache poisoning via HTTP/2 request tunnelling

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-41D1AD66CF28CB5E`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-19/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-19/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning via HTTP/2 request tunnelling! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning via HTTP/2 request tunnelling! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆

## Objective

Reproduce the documented solution for Web cache poisoning via HTTP/2 request tunnelling and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

burpsuite, python

## Phases

### exploitation: Exploitation

Home page: In here, we can try to send a HTTP/2 request to see the web application accept it or not: It accepts HTTP/2 requests. Then, we can try to smuggle an arbitrary header in the :path pseudo-header: As you can see, we still receive a normal response, which means we're able to inject arbitrary headers via the :path. Then, we can use the request tunnelling to perform web cache poisoning. First, change the request method to HEAD: Next, use the :path pseudo-header to tunnel a request for anoth

**Expected:** ┌[siunam♥earth]-(~/ctf/Portswigger-Labs/HTTP-Request-Smuggling)-[2023.02.26|13:15:52(HKT)]
└> python3
[...]
>>> payload = 'alert(1)'
>>> print(payload + 'A' * (8512 - len(payload)))
alert(1)AAAAAAAAAAAAA[...]

### exploitation: Exploitation (command 2)

Home page: In here, we can try to send a HTTP/2 request to see the web application accept it or not: It accepts HTTP/2 requests. Then, we can try to smuggle an arbitrary header in the :path pseudo-header: As you can see, we still receive a normal response, which means we're able to inject arbitrary headers via the :path. Then, we can use the request tunnelling to perform web cache poisoning. First, change the request method to HEAD: Next, use the :path pseudo-header to tunnel a request for anoth

```bash
┌[siunam♥earth]-(~/ctf/Portswigger-Labs/HTTP-Request-Smuggling)-[2023.02.26|13:11:04(HKT)]
└> python3 -c "print('A'*8512)"
AAA[...]
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Portswigger-Labs/HTTP-Request-Smuggling)-[2023.02.26|13:15:52(HKT)]
└> python3
[...]
>>> payload = 'alert(1)'
>>> print(payload + 'A' * (8512 - len(payload)))
alert(1)AAAAAAAAAAAAA[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-19/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-19/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

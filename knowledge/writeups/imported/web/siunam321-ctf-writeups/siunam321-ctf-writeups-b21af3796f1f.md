# findme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6B209178C06BD97`
> Repository: siunam321/CTF-Writeups
> Original path: picoCTF-2023/Web-Exploitation/findme/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Web-Exploitation/findme/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for findme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)

## Tools

burpsuite

## Phases

### enumeration: Enumeration

Home page: In here, we see there's a login page! Let's try test:test: Nope. We need to try test:test!: Now, what I would like to do is fire up Burp Suite, and proxying ALL the HTTP traffics. Burp Suite HTTP history: When we click the "test" button, it'll send a POST request to /login, with parameter username and password. If we're authenticated, it'll redirect us to */next-page/id=cGljb0NURntwcm94aWVzX2Fs*. /next-page/id=cGljb0NURntwcm94aWVzX2Fs: In this page, it has a JavaScript code: After 2 s

```js
setTimeout(function () {
   // after 2 seconds
   window.location = "/next-page/id=bF90aGVfd2F5X2UzMWJiNzZkfQ==";
}, 0.5)
```

**Expected:** we see there's a login page! Let's try test:test: Nope.

### enumeration: Enumeration (command 2)

Home page: In here, we see there's a login page! Let's try test:test: Nope. We need to try test:test!: Now, what I would like to do is fire up Burp Suite, and proxying ALL the HTTP traffics. Burp Suite HTTP history: When we click the "test" button, it'll send a POST request to /login, with parameter username and password. If we're authenticated, it'll redirect us to */next-page/id=cGljb0NURntwcm94aWVzX2Fs*. /next-page/id=cGljb0NURntwcm94aWVzX2Fs: In this page, it has a JavaScript code: After 2 s

Documented artifact:
cGljb0NURntwcm94aWVzX2FsbF90aGVfd2F5X2UzMWJiNzZkfQ==

**Expected:** we see there's a login page! Let's try test:test: Nope.

### enumeration: Enumeration (command 3)

Home page: In here, we see there's a login page! Let's try test:test: Nope. We need to try test:test!: Now, what I would like to do is fire up Burp Suite, and proxying ALL the HTTP traffics. Burp Suite HTTP history: When we click the "test" button, it'll send a POST request to /login, with parameter username and password. If we're authenticated, it'll redirect us to */next-page/id=cGljb0NURntwcm94aWVzX2Fs*. /next-page/id=cGljb0NURntwcm94aWVzX2Fs: In this page, it has a JavaScript code: After 2 s

```bash
┌[siunam♥earth]-(~/ctf/picoCTF-2023)-[2023.03.15|19:57:49(HKT)]
└> echo 'cGljb0NURntwcm94aWVzX2FsbF90aGVfd2F5X2UzMWJiNzZkfQ==' | base64 -d
<REDACTED_FLAG>
```

**Expected:** we see there's a login page! Let's try test:test: Nope.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoCTF-2023/Web-Exploitation/findme/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Web-Exploitation/findme/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

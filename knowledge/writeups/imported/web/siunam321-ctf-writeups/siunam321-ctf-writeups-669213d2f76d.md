# Manipulating WebSocket messages to exploit vulnerabilities

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BB4E722742977C00`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/WebSockets/WS-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/WebSockets/WS-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Manipulating WebSocket messages to exploit vulnerabilities! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Manipulating WebSocket messages to exploit vulnerabilities! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Manipulating WebSocket messages to exploit vulnerabilities and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Live chat: To intercept WebSocket messages, we can use Burp Suite: As you can see, the live chat feature is using WebSockets. Let's try to send some messages: In here, we can see that the a WebSocket message is being sent to the server, and the contents of the message are transmitted to another chat user! Hmm... What if I send a XSS payload to another chat user? Payload: We did it!

Documented artifact:

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/WebSockets/WS-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/WebSockets/WS-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

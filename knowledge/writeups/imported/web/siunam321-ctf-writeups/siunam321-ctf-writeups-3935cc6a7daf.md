# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CEE2E76F867D3E4`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS using web messages and a JavaScript URL! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS using web messages and a JavaScript URL! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

file

## Phases

### exploitation: Exploitation

Home page: View source page: In this web message, it's vulnerable to DOM-based XSS, as it doesn't verify the origin of incoming messages correctly in the event listener, properties and functions that are called by the event listener. Also, we can also see a sink (Dangerous function): innerHTML. It allows us to write HTML code to the element. Armed with above information, we can host a malicious HTML file that contains

Documented artifact:
As the event listener does not verify the origin of the message, and the `postMessage()` method specifies the `targetOrigin` `"*"`, the event listener accepts the payload and passes it into the `innerHTML` sink.

Let's go to the exploit server to host the payload, and test it:

It worked! Let's deliver the payload to victim:

# What we've learned:

1. DOM XSS using web messages

**Expected:** [...]

Ads to be inserted here

[...]

### exploitation: Exploitation

Home page: View source page: In this web message, it's vulnerable to DOM-based XSS, as it doesn't verify the origin of incoming messages correctly in the event listener, properties and functions that are called by the event listener. Also, we can see a sink (Dangerous function): location.href. It allows us to redirect to a page. But before it do that, it checks the message data contains http: or https:. Armed with above information, we can host a malicious HTML file that contains

### exploitation: Exploitation (command 2)

Home page: View source page: In this web message, it's vulnerable to DOM-based XSS, as it doesn't verify the origin of incoming messages correctly in the event listener, properties and functions that are called by the event listener. Also, we can see a sink (Dangerous function): location.href. It allows us to redirect to a page. But before it do that, it checks the message data contains http: or https:. Armed with above information, we can host a malicious HTML file that contains

Documented artifact:
As the event listener does not verify the origin of the message, and the `postMessage()` method specifies the `targetOrigin` `"*"`, the event listener accepts the payload and passes it into the `location.href` sink.

The `postMessage()` method payload is to set the `location.href` sink to `javascript:print()`, and the `//` is to comment out the rest of the JavaScript code. Then, the `https:` is to pass the `indexOf()` check.

Let's host it on the exploit server, and test it:

It worked! Let's deliver it to victim:

# What we've learned:

1. DOM XSS using web messages and a JavaScript URL

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-1/README.md
- Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

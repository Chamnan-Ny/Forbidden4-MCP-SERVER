# Discovering vulnerabilities quickly with targeted scanning

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3AC8616EEBB9A82`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Essential-Skills/Essential-Skills-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Essential-Skills/Essential-Skills-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Discovering vulnerabilities quickly with targeted scanning! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Discovering vulnerabilities quickly with targeted scanning! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Discovering vulnerabilities quickly with targeted scanning and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Scanning a specific request
- Out-of-band resource load
- XInclude attacks
- XInclude attacks (command 2)

## Tools

burpsuite, file

## Phases

### recon: Scanning a specific request

When you come across an interesting function or behavior, your first instinct may be to send the relevant requests to Repeater or Intruder and investigate further. But it's often beneficial to hand the request to Burp Scanner as well. It can get to work on the more repetitive aspects of testing while you put your skills to better use elsewhere. If you right-click on a request and select Do active scan, Burp Scanner will use its default configuration to audit only this request. This may not catch

Documented artifact:

### exploitation: Out-of-band resource load

Out-of-band resource load arises when it is possible to induce an application to fetch content from an arbitrary external location, and incorporate that content into the application's own response(s). That sounds like an SSRF attack but external location, we can try to exploit that! To do so, we can try to fetch internal /etc/passwd content: "Content is not allowed in prolog"?? If you take a closer look at the payload, it's using *XInclude*.

Documented artifact:

### exploitation: XInclude attacks

Some applications receive client-submitted data, embed it on the server-side into an XML document, and then parse the document. An example of this occurs when client-submitted data is placed into a back-end SOAP request, which is then processed by the backend SOAP service. In this situation, you cannot carry out a classic XXE attack, because you don't control the entire XML document and so cannot define or modify a DOCTYPE element. However, you might be able to use XInclude instead. XInclude is

Documented artifact:

### exploitation: XInclude attacks (command 2)

Some applications receive client-submitted data, embed it on the server-side into an XML document, and then parse the document. An example of this occurs when client-submitted data is placed into a back-end SOAP request, which is then processed by the backend SOAP service. In this situation, you cannot carry out a classic XXE attack, because you don't control the entire XML document and so cannot define or modify a DOCTYPE element. However, you might be able to use XInclude instead. XInclude is

Documented artifact:

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Essential-Skills/Essential-Skills-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Essential-Skills/Essential-Skills-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

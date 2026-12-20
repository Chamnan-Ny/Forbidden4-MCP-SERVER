# Server-side request forgery (SSRF)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67CD08FDC60E4E00`
> Repository: url/portswigger-net-448e35c7ac
> Original path: https://portswigger.net/web-security/ssrf
> Source: https://portswigger.net/web-security/ssrf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Server-side request forgery is a web security vulnerability that allows an attacker to cause the server-side application to make requests to an unintended location. In a typical SSRF attack, the attacker might cause the server to make a connection to internal-only services within the organization's infrastructure. In other cases, they may be able to force the server to connect to arbitrary external systems. This could leak sensitive data, such as authorization credentials.

## Concept

Server-side request forgery is a web security vulnerability that allows an attacker to cause the server-side application to make requests to an unintended location. In a typical SSRF attack, the attacker might cause the server to make a connection to internal-only services within the organization's infrastructure. In other cases, they may be able to force the server to connect to arbitrary external systems. This could leak sensitive data, such as authorization credentials.

## Objective

Reproduce the documented solution for Server-side request forgery (SSRF) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What is the impact of SSRF attacks?
- Common SSRF attacks
- SSRF attacks against the server
- SSRF attacks against other back-end systems

## Tools

strings

## Phases

### exploitation: What is the impact of SSRF attacks?

A successful SSRF attack can often result in unauthorized actions or access to data within the organization. This can be in the vulnerable application, or on other back-end systems that the application can communicate with. In some situations, the SSRF vulnerability might allow an attacker to perform arbitrary command execution. An SSRF exploit that causes connections to external third-party systems might result in malicious onward attacks. These can appear to originate from the organization hos

### exploitation: Common SSRF attacks

SSRF attacks often exploit trust relationships to escalate an attack from the vulnerable application and perform unauthorized actions. These trust relationships might exist in relation to the server, or in relation to other back-end systems within the same organization.

### exploitation: SSRF attacks against the server

In an SSRF attack against the server, the attacker causes the application to make an HTTP request back to the server that is hosting the application, via its loopback network interface. This typically involves supplying a URL with a hostname like 127.0.0.1 (a reserved IP address that points to the loopback adapter) or localhost (a commonly used name for the same adapter). For example, imagine a shopping application that lets the user view whether an item is in stock in a particular store. To pro

**Expected:** return this to the user.

### exploitation: SSRF attacks against other back-end systems

In some cases, the application server is able to interact with back-end systems that are not directly reachable by users. These systems often have non-routable private IP addresses. The back-end systems are normally protected by the network topology, so they often have a weaker security posture. In many cases, internal back-end systems contain sensitive functionality that can be accessed without authentication by anyone who is able to interact with the systems. In the previous example, imagine t

### exploitation: Finding hidden attack surface for SSRF vulnerabilities

Many server-side request forgery vulnerabilities are easy to find, because the application's normal traffic involves request parameters containing full URLs. Other examples of SSRF are harder to locate.

## Source

- Repository: `url/portswigger-net-448e35c7ac`
- Path: `https://portswigger.net/web-security/ssrf`
- Commit: ``
- URL: https://portswigger.net/web-security/ssrf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

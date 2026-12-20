# OAuth 2.0 authentication vulnerabilities

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8AB952D034E1C434`
> Repository: url/portswigger-net-ddfb600d38
> Original path: https://portswigger.net/web-security/oauth
> Source: https://portswigger.net/web-security/oauth
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

If you're already familiar with the basic concepts behind OAuth vulnerabilities and just want to practice exploiting them on some realistic, deliberately vulnerable targets, you can access all of the labs in this topic from the link below. View all OAuth labs

## Concept

If you're already familiar with the basic concepts behind OAuth vulnerabilities and just want to practice exploiting them on some realistic, deliberately vulnerable targets, you can access all of the labs in this topic from the link below. View all OAuth labs

## Objective

Reproduce the documented solution for OAuth 2.0 authentication vulnerabilities and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon
- Exploiting OAuth authentication vulnerabilities

## Tools

burpsuite, file

## Phases

### recon: Recon

Doing some basic recon of the OAuth service being used can point you in the right direction when it comes to identifying vulnerabilities. It goes without saying that you should study the various HTTP interactions that make up the OAuth flow - we'll go over some specific things to look out for later. If an external OAuth service is used, you should be able to identify the specific provider from the hostname to which the authorization request is sent. As these services provide a public API, there

**Expected:** return a JSON configuration file containing key information, such as details of additional features that may be supported.

### exploitation: Exploiting OAuth authentication vulnerabilities

Vulnerabilities can arise in the client application's implementation of OAuth as well as in the configuration of the OAuth service itself. In this section, we'll show you how to exploit some of the most common vulnerabilities in both of these contexts. Vulnerabilities in the client application Improper implementation of the implicit grant type LABS Flawed CSRF protection LABS Improper implementation of the implicit grant type LABS Flawed CSRF protection LABS Vulnerabilities in the OAuth service

**Expected:** show you how to exploit some of the most common vulnerabilities in both of these contexts.

## Source

- Repository: `url/portswigger-net-ddfb600d38`
- Path: `https://portswigger.net/web-security/oauth`
- Commit: ``
- URL: https://portswigger.net/web-security/oauth

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

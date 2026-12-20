# BrowExt - ClickJacking

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1753FEE0453D65AF`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/browser-extension-pentesting-methodology/browext-clickjacking.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/browser-extension-pentesting-methodology/browext-clickjacking.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

This page is going to abuse a ClickJacking vulnerability in a Browser extension.\ If you don't know what ClickJacking is check: {% content-ref url="../clickjacking.md" %} clickjacking.md {% endcontent-ref %} Extensions contains the file manifest.json and that JSON file has a field web_accessible_resources. Here's what the Chrome docs say about it: These resources would then be available in a webpage via the URL chrome-extension://[PACKAGE ID]/[PATH], which can be generated with the extension.getURL method. Allowlisted resources are served with appropriate CORS headers, so they're available via mechanisms like XHR.1 The web_accessible_resources in a browser extension are not just accessible v

## Concept

This page is going to abuse a ClickJacking vulnerability in a Browser extension.\ If you don't know what ClickJacking is check: {% content-ref url="../clickjacking.md" %} clickjacking.md {% endcontent-ref %} Extensions contains the file manifest.json and that JSON file has a field web_accessible_resources. Here's what the Chrome docs say about it: These resources would then be available in a webpage via the URL chrome-extension://[PACKAGE ID]/[PATH], which can be generated with the extension.getURL method. Allowlisted resources are served with appropriate CORS headers, so they're available via mechanisms like XHR.1 The web_accessible_resources in a browser extension are not just accessible v

## Objective

Reproduce the documented solution for BrowExt - ClickJacking and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PrivacyBadger Example

## Tools

file

## Phases

### analysis: PrivacyBadger Example

In the extension PrivacyBadger, a vulnerability was identified related to the skin/ directory being declared as web_accessible_resources in the following manner (Check the original blog post): This configuration led to a potential security issue. Specifically, the skin/popup.html file, which is rendered upon interaction with the PrivacyBadger icon in the browser, could be embedded within an iframe. This embedding could be exploited to deceive users into inadvertently clicking on "Disable Privacy

Documented artifact:
"web_accessible_resources": [
  "skin/*",
  "icons/*"
]

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/browser-extension-pentesting-methodology/browext-clickjacking.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/browser-extension-pentesting-methodology/browext-clickjacking.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

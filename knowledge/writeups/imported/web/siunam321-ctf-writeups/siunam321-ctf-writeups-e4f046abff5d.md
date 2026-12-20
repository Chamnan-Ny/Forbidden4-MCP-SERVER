# DOM-based open redirection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6CB0FA1EF589FEE8`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-4/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM-based open redirection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM-based open redirection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for DOM-based open redirection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: In the home page, we can view other posts: View source page: As you can see, the "Back to Blog" link has an interesting onclick event. Beautified: Let's break it down: It checks the location object has url=http://anything.com or url=https://anything.com. If it has, then set the location.href attribute's property to http://anything.com or https://anything.com: Armed with above information, it's vulnerable to DOM-based open redirect. To exploit that, we can append the payload as the GET

Documented artifact:

    Back to Blog

### exploitation: Exploitation (command 2)

Home page: In the home page, we can view other posts: View source page: As you can see, the "Back to Blog" link has an interesting onclick event. Beautified: Let's break it down: It checks the location object has url=http://anything.com or url=https://anything.com. If it has, then set the location.href attribute's property to http://anything.com or https://anything.com: Armed with above information, it's vulnerable to DOM-based open redirect. To exploit that, we can append the payload as the GET

```js
returnUrl = /url=(https?:\/\/.+)/.exec(location);

if (returnUrl) {
	location.href = returnUrl[1];
} else {
	location.href = "/"
}
```

### exploitation: Exploitation (command 3)

Home page: In the home page, we can view other posts: View source page: As you can see, the "Back to Blog" link has an interesting onclick event. Beautified: Let's break it down: It checks the location object has url=http://anything.com or url=https://anything.com. If it has, then set the location.href attribute's property to http://anything.com or https://anything.com: Armed with above information, it's vulnerable to DOM-based open redirect. To exploit that, we can append the payload as the GET

```bash
/post?postId=7&url=https://exploit-0abd007e03655508c0bc0e3d01ea0028.exploit-server.net/
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-4/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

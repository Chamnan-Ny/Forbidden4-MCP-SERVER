# H2.CL request smuggling

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F087A02883250615`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-12/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-12/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: H2.CL request smuggling! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: H2.CL request smuggling! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for H2.CL request smuggling and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

burpsuite, file

## Phases

### exploitation: Exploitation

Home page: View source page: As you can see, it loaded a JavaScript file from /resources/js/analyticsFetcher.js: What this JavaScript will do is: After 5 seconds, create a new element Append it to the HTML body Generate a pseudo-random user ID Finally, set the element's src attribute to /resources/js/analytics.js, and the GET parameter: generated user ID Hmm... What's that /resources/js/analytics.js doing? This JavaScript will: Generate a pseudo-random ID Send a GET request to /analytics with pa

```js
setTimeout(() => {
    const script = document.createElement('script');
    document.body.appendChild(script);
    uid = Math.random().toString(10).substr(2, 10);
    script.src = '/resources/js/analytics.js?uid=' + uid;
}, 5000);
```

**Expected:** [...]

[...]

### exploitation: Exploitation (command 2)

Home page: View source page: As you can see, it loaded a JavaScript file from /resources/js/analyticsFetcher.js: What this JavaScript will do is: After 5 seconds, create a new element Append it to the HTML body Generate a pseudo-random user ID Finally, set the element's src attribute to /resources/js/analytics.js, and the GET parameter: generated user ID Hmm... What's that /resources/js/analytics.js doing? This JavaScript will: Generate a pseudo-random ID Send a GET request to /analytics with pa

```js
function randomString(length, chars) {
    var result = '';
    for (var i = length; i > 0; --i) result += chars[Math.floor(Math.random() * chars.length)];
    return result;
}
var id = randomString(16, '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ');
fetch('/analytics?id=' + id)
```

**Expected:** [...]

[...]

### exploitation: Exploitation (command 3)

Home page: View source page: As you can see, it loaded a JavaScript file from /resources/js/analyticsFetcher.js: What this JavaScript will do is: After 5 seconds, create a new element Append it to the HTML body Generate a pseudo-random user ID Finally, set the element's src attribute to /resources/js/analytics.js, and the GET parameter: generated user ID Hmm... What's that /resources/js/analytics.js doing? This JavaScript will: Generate a pseudo-random ID Send a GET request to /analytics with pa

Documented artifact:
POST / HTTP/2
Host: 0a42003e03d51d61c02d0feb00e80099.web-security-academy.net
Content-Type: application/x-www-form-urlencoded
Content-Length: 0

GET /404pls HTTP/1.1
Host: 0a42003e03d51d61c02d0feb00e80099.web-security-academy.net
Content-Length: 25

smuggled=yes

**Expected:** [...]

[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-12/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/HTTP-Request-Smuggling/Smuggling-12/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

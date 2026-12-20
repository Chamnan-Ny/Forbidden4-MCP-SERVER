---
id: challenge-h2-cl-request-smuggling-f2d03a
name: H2.CL request smuggling
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: H2.CL request smuggling! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆
category: web
triggers: [h2.cl request smuggling, general, unknown, h2.cl, request, smuggling]
tools: [burpsuite, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-7bcfb0313129
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# H2.CL request smuggling

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-7bcfb0313129.json` (`TECH-F087A02883250615`)
**Source validation:** `imported`

## When to use

- H2.CL request smuggling
- general
- Unknown

## Steps

### 1. Exploitation

Home page: View source page: As you can see, it loaded a JavaScript file from /resources/js/analyticsFetcher.js: What this JavaScript will do is: After 5 seconds, create a new element Append it to the HTML body Generate a pseudo-random user ID Finally, set the element's src attribute to /resources/js/analytics.js, and the GET parameter: generated user ID Hmm... What's that /resources/js/analytics.js doing? This JavaScript will: Generate a pseudo-random ID Send a GET request to /analytics with pa

```bash
setTimeout(() => {
    const script = document.createElement('script');
    document.body.appendChild(script);
    uid = Math.random().toString(10).substr(2, 10);
    script.src = '/resources/js/analytics.js?uid=' + uid;
}, 5000);
```

**Expected:** [...] [...]

### 2. Exploitation (command 2)

Home page: View source page: As you can see, it loaded a JavaScript file from /resources/js/analyticsFetcher.js: What this JavaScript will do is: After 5 seconds, create a new element Append it to the HTML body Generate a pseudo-random user ID Finally, set the element's src attribute to /resources/js/analytics.js, and the GET parameter: generated user ID Hmm... What's that /resources/js/analytics.js doing? This JavaScript will: Generate a pseudo-random ID Send a GET request to /analytics with pa

```bash
function randomString(length, chars) {
    var result = '';
    for (var i = length; i > 0; --i) result += chars[Math.floor(Math.random() * chars.length)];
    return result;
}
var id = randomString(16, '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ');
fetch('/analytics?id=' + id)
```

**Expected:** [...] [...]

### 3. Exploitation (command 3)

Home page: View source page: As you can see, it loaded a JavaScript file from /resources/js/analyticsFetcher.js: What this JavaScript will do is: After 5 seconds, create a new element Append it to the HTML body Generate a pseudo-random user ID Finally, set the element's src attribute to /resources/js/analytics.js, and the GET parameter: generated user ID Hmm... What's that /resources/js/analytics.js doing? This JavaScript will: Generate a pseudo-random ID Send a GET request to /analytics with pa Documented artifact: POST / HTTP/2 Host: 0a42003e03d51d61c02d0feb00e80099.web-security-academy.net Content-Type: application/x-www-form-urlencoded Content-Length: 0 GET /404pls HTTP/1.1 Host: 0a42003e03d51d61c02d0feb00e80099.web-security-academy.net Content-Length: 25 smuggled=yes

**Expected:** [...] [...]

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

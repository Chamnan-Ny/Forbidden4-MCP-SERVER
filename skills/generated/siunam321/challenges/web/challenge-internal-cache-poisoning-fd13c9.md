---
id: challenge-internal-cache-poisoning-fd13c9
name: Internal cache poisoning
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Internal cache poisoning! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆
category: web
triggers: [internal cache poisoning, general, unknown, internal, cache, poisoning]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-975a2af52930
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Internal cache poisoning

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-975a2af52930.json` (`TECH-C2A0A58D3A4B46F7`)
**Source validation:** `imported`

## When to use

- Internal cache poisoning
- general
- Unknown

## Steps

### 1. Exploitation

Home page: View source page: As you can see, it has a canonical element, and loaded 2 JavaScript files: analytics.js, geolocate.js. analytics.js: geolocate.js: Also, it seems like the src and href are dynamically generated? Let's use a HTTP header called X-Forwarded-Host to change the host value: In here, we can control the host of analytics.js. Also, we can add a GET parameter in /, and the canonical element is reflected: That being said, we can control the host of both elements, and GET parame

```bash
function randomString(length, chars) {
    var result = '';
    for (var i = length; i > 0; --i) result += chars[Math.floor(Math.random() * chars.length)];
    return result;
}
var id = randomString(16, '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ');
fetch('/analytics?id=' + id)
```

**Expected:** [...] trackingID='bRsp6pn2AnfToVhm'

### 2. Exploitation (command 2)

Home page: View source page: As you can see, it has a canonical element, and loaded 2 JavaScript files: analytics.js, geolocate.js. analytics.js: geolocate.js: Also, it seems like the src and href are dynamically generated? Let's use a HTTP header called X-Forwarded-Host to change the host value: In here, we can control the host of analytics.js. Also, we can add a GET parameter in /, and the canonical element is reflected: That being said, we can control the host of both elements, and GET parame

```bash
const setCountryCookie = (country) => { document.cookie = 'country=' + country; };
const setLangCookie = (lang) => { document.cookie = 'lang=' + lang; };
loadCountry({"country":"United Kingdom"});
```

**Expected:** [...] trackingID='bRsp6pn2AnfToVhm'

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

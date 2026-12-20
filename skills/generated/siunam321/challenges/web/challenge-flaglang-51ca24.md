---
id: challenge-flaglang-51ca24
name: flaglang
description: 607 solves / 133 points Author: r2uwu2 Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [flaglang, general, la ctf 2024]
tools: [burpsuite, curl, netcat, file]
artifacts: [.zip, .json, .yaml]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-57d4e14c8e80
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# flaglang

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-57d4e14c8e80.json` (`TECH-3F3FE6568BECD566`)
**Source validation:** `imported`

## When to use

- flaglang
- general
- LA CTF 2024

## Steps

### 1. Enumeration

Index page: In here, we can get the translated version of the word "Hello world" from English to many different languages: Burp Suite HTTP history: When we selected a country, it'll send a GET request to /view with parameter name country and value asynchronously. By playing around, I found that there's a "country" called Flagistan: When I select that option, it just gave me the flag?? Uhhh... Pretty sure its unintended?... To figure out why, let's dive into the source code of this web applicatio

```bash
┌[siunam♥Mercury]-(~/ctf/LA-CTF-2024/web/flaglang)-[2024.02.19|10:13:45(HKT)]
└> file flaglang.zip
flaglang.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
┌[siunam♥Mercury]-(~/ctf/LA-CTF-2024/web/flaglang)-[2024.02.19|10:13:46(HKT)]
└> unzip flaglang.zip
Archive:  flaglang.zip
  inflating: Dockerfile
  inflating: package.json
  inflating: package-lock.json
   creating: src/
  inflating: src/index.html
  inflating: src/app.js
  inflating: src/countries.yaml
   creating: src/assets/
  inflating: src/assets/style.css
  inflating: src/assets/flag.js
```

**Expected:** const crypto = require('crypto'); const fs = require('fs'); const path = require('path'); const express = require('express'); const cookieParser = require('cookie-parser'); const yaml = require('yaml'); const yamlPath = path.join(__dirname, 'countries.yaml'); const countryData = yaml.parse(fs.readFileSync(yamlPath).toString()); const countries = new Set(Object.keys(countryData)); const countryList = JSON.stringify(btoa(JSON.stringify(Object.keys(countryData)))); const isoLookup = Object.fromEntr

### 2. Enumeration (command 2)

Index page: In here, we can get the translated version of the word "Hello world" from English to many different languages: Burp Suite HTTP history: When we selected a country, it'll send a GET request to /view with parameter name country and value asynchronously. By playing around, I found that there's a "country" called Flagistan: When I select that option, it just gave me the flag?? Uhhh... Pretty sure its unintended?... To figure out why, let's dive into the source code of this web applicatio

```bash
app.get('/view', (req, res) => {
  if (!req.query.country) {
    res.status(400).json({ err: 'please give a country' });
    return;
  }
  if (!countries.has(req.query.country)) {
    res.status(400).json({ err: 'please give a valid country' });
    return;
  }
  const country = countryData[req.query.country];
  const userISO = req.signedCookies.iso;
  if (country.deny.includes(userISO)) {
    res.status(400).json({ err: `${req.query.country} has an embargo on your country` });
    return;
  }
  res.status(200).json({ msg: country.msg, iso: country.iso });
});
```

**Expected:** const crypto = require('crypto'); const fs = require('fs'); const path = require('path'); const express = require('express'); const cookieParser = require('cookie-parser'); const yaml = require('yaml'); const yamlPath = path.join(__dirname, 'countries.yaml'); const countryData = yaml.parse(fs.readFileSync(yamlPath).toString()); const countries = new Set(Object.keys(countryData)); const countryList = JSON.stringify(btoa(JSON.stringify(Object.keys(countryData)))); const isoLookup = Object.fromEntr

### 3. Exploitation

So, to get the flag, we can just send a GET request to /view with parameter country=Flagistan without any cookies. In my case, when I first explore the web application, there's no cookies have been set: Which is very weird, the iso cookie should be set when I first visited the index page (/). Anyway, based on the information in above, we can get the flag! (Get the flag in a beautiful way using jq): Flag: <REDACTED_FLAG>

```bash
┌[siunam♥Mercury]-(~/ctf/LA-CTF-2024/web/flaglang)-[2024.02.19|10:37:29(HKT)]
└> curl -s https://flaglang.chall.lac.tf/view?country=Flagistan | jq -r '.msg'
<REDACTED_FLAG>
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/LA-CTF-2024/web/flaglang)-[2024.02.19|10:14:10(HKT)] └> curl https://flaglang.chall.lac.tf/view?country=Flagistan {"msg":"<REDACTED_FLAG>","iso":"FL"}

## Placeholders to review

`HKT`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

# Internal cache poisoning

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C2A0A58D3A4B46F7`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-Cache-Poisoning/Cache-13/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-13/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Internal cache poisoning! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Internal cache poisoning! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Objective

Reproduce the documented solution for Internal cache poisoning and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Phases

### exploitation: Exploitation

Home page: View source page: As you can see, it has a canonical element, and loaded 2 JavaScript files: analytics.js, geolocate.js. analytics.js: geolocate.js: Also, it seems like the src and href are dynamically generated? Let's use a HTTP header called X-Forwarded-Host to change the host value: In here, we can control the host of analytics.js. Also, we can add a GET parameter in /, and the canonical element is reflected: That being said, we can control the host of both elements, and GET parame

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

    trackingID='bRsp6pn2AnfToVhm'

### exploitation: Exploitation (command 2)

Home page: View source page: As you can see, it has a canonical element, and loaded 2 JavaScript files: analytics.js, geolocate.js. analytics.js: geolocate.js: Also, it seems like the src and href are dynamically generated? Let's use a HTTP header called X-Forwarded-Host to change the host value: In here, we can control the host of analytics.js. Also, we can add a GET parameter in /, and the canonical element is reflected: That being said, we can control the host of both elements, and GET parame

```js
const setCountryCookie = (country) => { document.cookie = 'country=' + country; };
const setLangCookie = (lang) => { document.cookie = 'lang=' + lang; };
loadCountry({"country":"United Kingdom"});
```

**Expected:** [...]

    trackingID='bRsp6pn2AnfToVhm'

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-Cache-Poisoning/Cache-13/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-13/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

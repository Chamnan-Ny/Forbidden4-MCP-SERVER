# Web cache poisoning to exploit a DOM vulnerability via a cache with strict cacheability criteria

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D5D8B704BC32025A`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-Cache-Poisoning/Cache-10/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-10/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning to exploit a DOM vulnerability via a cache with strict cacheability criteria! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning to exploit a DOM vulnerability via a cache with strict cacheability criteria! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Web cache poisoning to exploit a DOM vulnerability via a cache with strict cacheability criteria and recover the flag.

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

Home page: Burp Suite HTTP history: In here, we see the / doesn't allow cache. View source page: As you can see, the website will load a JavaScript called geolocate.js: It also ran a JavaScript function called initGeoLocate(), which parses the data.host JSON data. geolocate.json: Let's break geolocate.js down! When the initGeoLocate() function is called, it'll: Send a GET request to geolocate.json and fetches it's JSON content Then it'll create an element, and set the src attribute to localShipp

```js
function initGeoLocate(jsonUrl)
{
    fetch(jsonUrl)
        .then(r => r.json())
        .then(j => {
            let geoLocateContent = document.getElementById('shipping-info');

            let img = document.createElement("img");
            img.setAttribute("src", "/resources/images/localShipping.svg");
            geoLocateContent.appendChild(img)

            let div = document.createElement("div");
            div.innerHTML = 'Free shipping to ' + j.country;
            geoLocateContent.appendChild(div)
        });
}
```

**Expected:** [...]

    data = {
    "host":"0ad3008703db2f5fc1725345009d0044.web-security-academy.net",
    "path":"/",
    }

[...]

[...]

    initGeoLocate('//' + data.host + '/resources/json/geolocate.json');

### exploitation: Exploitation (command 2)

Home page: Burp Suite HTTP history: In here, we see the / doesn't allow cache. View source page: As you can see, the website will load a JavaScript called geolocate.js: It also ran a JavaScript function called initGeoLocate(), which parses the data.host JSON data. geolocate.json: Let's break geolocate.js down! When the initGeoLocate() function is called, it'll: Send a GET request to geolocate.json and fetches it's JSON content Then it'll create an element, and set the src attribute to localShipp

Documented artifact:
{
    "country": "United Kingdom"
}

**Expected:** [...]

    data = {
    "host":"0ad3008703db2f5fc1725345009d0044.web-security-academy.net",
    "path":"/",
    }

[...]

[...]

    initGeoLocate('//' + data.host + '/resources/json/geolocate.json');

### exploitation: Exploitation (command 3)

Home page: Burp Suite HTTP history: In here, we see the / doesn't allow cache. View source page: As you can see, the website will load a JavaScript called geolocate.js: It also ran a JavaScript function called initGeoLocate(), which parses the data.host JSON data. geolocate.json: Let's break geolocate.js down! When the initGeoLocate() function is called, it'll: Send a GET request to geolocate.json and fetches it's JSON content Then it'll create an element, and set the src attribute to localShipp

Documented artifact:

    data = {
    "host":"0ad3008703db2f5fc1725345009d0044.web-security-academy.net",
    "path":"/",
    }

**Expected:** [...]

    data = {
    "host":"0ad3008703db2f5fc1725345009d0044.web-security-academy.net",
    "path":"/",
    }

[...]

[...]

    initGeoLocate('//' + data.host + '/resources/json/geolocate.json');

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-Cache-Poisoning/Cache-10/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-10/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

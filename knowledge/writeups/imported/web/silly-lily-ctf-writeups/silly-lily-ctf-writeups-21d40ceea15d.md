# The Gauntlet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B0897461331B0E4C`
> Repository: silly-lily/CTF-Writeups
> Original path: 2024_wolvctf/web/The_Gauntlet/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_wolvctf/web/The_Gauntlet/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** 2024 Wolvctf
**Difficulty:** 

## Description

Can you survive the gauntlet? 10 mini web challenges are all that stand between you and the flag.

## Concept

Reproduce the documented solution for The Gauntlet and recover the flag.

## Objective

Reproduce the documented solution for The Gauntlet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Page 7: If you can visit this page 500 times, a secret will be revealed.
- Page 8: If you can visit this page 500 times, a secret will be revealed.
- Page 9: If you can visit this page {PAGE9_COUNTER_LIMIT} times, a secret will be revealed.

## Tools

curl, python

## Phases

### analysis: Page 7: If you can visit this page 500 times, a secret will be revealed.

We see that we need to visit our page 500 times. We use the JavaScript console to set the cookie-counter cookie to 500. We refresh the page and find /hidden00127595382036382

```javascript
document.cookie = 'cookie-counter=500'
```

**Expected:** We see that we need to visit our page 500 times.

### analysis: Page 8: If you can visit this page 500 times, a secret will be revealed.

We see that we need to visit our page 500 times again. We check the cookie and find the cookie is now jwt-cookie-counter=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJjb3VudGVyIjoyfQ.XvkQEJyoYw1flG_ojvYeHqGvbfbixv_C0ZjRKO13dTI. Additionally, we find a comment in the HTML Source Code: . We use https://jwt.io/. We put the jwt-cookie-counter value into the encoded text box. On the Decoded side we set counter: 500 in the payload:data text box and replace your-256-bit-secret with wolvsec in verify signatur

```javascript
document.cookie='jwt-cookie-counter=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJjb3VudGVyIjo1MDB9.LW10TYVnD5j3ffWMi_Es3UrusiIyWBum23O6yUUUrrc'
```

**Expected:** We see that we need to visit our page 500 times again.

### analysis: Page 9: If you can visit this page {PAGE9_COUNTER_LIMIT} times, a secret will be revealed.

We see that we need to visit our page 1000 times. We use python to send requests to https://gauntlet-okntin33tq-ul.a.run.app/hidden83365193635473293. We save the cookies after each request and send those saved cookies with the next request. We do this 1000 times. In our output we find /flag620873537329327365.

```python
import requests

url = 'https://gauntlet-okntin33tq-ul.a.run.app/hidden83365193635473293'

res = requests.get(url)
cookies = res.cookies

cookies = res.cookies
for i in range (0,1000):
  
    res = requests.get(url, cookies=cookies)
    cookies = res.cookies

print(res.text)
```

**Expected:** We see that we need to visit our page 1000 times.

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2024_wolvctf/web/The_Gauntlet/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_wolvctf/web/The_Gauntlet/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

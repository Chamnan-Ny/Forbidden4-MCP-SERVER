---
id: challenge-who-are-you-d071d1
name: Who are you?
description: Obligatory meme: Now when I opened the link I saw the following: Oh? Any idea how we could specify what browser we are using? Try pressing Ctrl+Shift+I and navigating to the Network tab, hit reload and look at the Request Headers field after clicking on mercury.picoctf.net on the left:
category: web
triggers: [who are you, general, unknown, who]
tools: [burpsuite, python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-74803d91c153
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Who are you?

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-74803d91c153.json` (`TECH-04D6D6F8B16E88E8`)
**Source validation:** `imported`

## When to use

- Who are you?
- general
- Unknown

## Steps

### 1. Solving the challenge

Obligatory meme: Now when I opened the link I saw the following: Oh? Any idea how we could specify what browser we are using? Try pressing Ctrl+Shift+I and navigating to the Network tab, hit reload and look at the Request Headers field after clicking on mercury.picoctf.net on the left: Documented artifact: Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9 Accept-Encoding: gzip, deflate Accept-Language: en-US,en;q=0.9,cs;q=0.8 Cache-Control: max-age=0 Connection: keep-alive Cookie: name=18 Host: mercury.picoctf.net:52362 sec-gpc: 1 Upgrade-Insecure-Requests: 1 User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36

### 2. Solving the challenge (command 2)

Obligatory meme: Now when I opened the link I saw the following: Oh? Any idea how we could specify what browser we are using? Try pressing Ctrl+Shift+I and navigating to the Network tab, hit reload and look at the Request Headers field after clicking on mercury.picoctf.net on the left:

```python
import requests

url = 'http://mercury.picoctf.net:52362'

params = { 'User-Agent' : 'PicoBrowser' }

r = requests.get(url, params=params)

print(r.text)
```

### 3. The steps...

After forwarding the request with User-Agent: PicoBrowser a new response! (in text from now on) Documented artifact: User-Agent: PicoBrowser DNT: 1 Referer: mercury.picoctf.net:52362 Date: 2018

**Expected:** I don't trust users visiting from another site ... User-Agent: PicoBrowser Referer: mercury.picoctf.net:52362 ... Sorry, this site only worked in 2018. ... User-Agent: PicoBrowser Referer: mercury.picoctf.net:52362 Date: 2018 ... I don't trust users who can be tracked. ... This website is only for people from Sweden. ... You're in Sweden but you don't speak Swedish?

### 4. The steps... (command 2)

After forwarding the request with User-Agent: PicoBrowser a new response! (in text from now on) Documented artifact: Host: mercury.picoctf.net:52362 User-Agent: PicoBrowser DNT: 1 Referer: mercury.picoctf.net:52362 Date: 2018 X-Forwarded-For: {target_ip}

**Expected:** I don't trust users visiting from another site ... User-Agent: PicoBrowser Referer: mercury.picoctf.net:52362 ... Sorry, this site only worked in 2018. ... User-Agent: PicoBrowser Referer: mercury.picoctf.net:52362 Date: 2018 ... I don't trust users who can be tracked. ... This website is only for people from Sweden. ... You're in Sweden but you don't speak Swedish?

### 5. The steps... (command 3)

After forwarding the request with User-Agent: PicoBrowser a new response! (in text from now on) Documented artifact: GET / HTTP/1.1 Host: mercury.picoctf.net:52362 Host: mercury.picoctf.net:52362 User-Agent: PicoBrowser DNT: 1 Referer: mercury.picoctf.net:52362 Date: 2018 X-Forwarded-For: {target_ip} Accept-Language: sv-SWE Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8 Accept-Language: en-US,en;q=0.5 Accept-Encoding: gzip, deflate Connection: close Upgrade-Insecure-Requests: 1 Cache-Control: max-age=0

**Expected:** I don't trust users visiting from another site ... User-Agent: PicoBrowser Referer: mercury.picoctf.net:52362 ... Sorry, this site only worked in 2018. ... User-Agent: PicoBrowser Referer: mercury.picoctf.net:52362 Date: 2018 ... I don't trust users who can be tracked. ... This website is only for people from Sweden. ... You're in Sweden but you don't speak Swedish?

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

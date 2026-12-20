# Who are you?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04D6D6F8B16E88E8`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: Who_are_you/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Who_are_you/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Obligatory meme: Now when I opened the link I saw the following: Oh? Any idea how we could specify what browser we are using? Try pressing Ctrl+Shift+I and navigating to the Network tab, hit reload and look at the Request Headers field after clicking on mercury.picoctf.net on the left:

## Concept

Obligatory meme: Now when I opened the link I saw the following: Oh? Any idea how we could specify what browser we are using? Try pressing Ctrl+Shift+I and navigating to the Network tab, hit reload and look at the Request Headers field after clicking on mercury.picoctf.net on the left:

## Objective

Reproduce the documented solution for Who are you? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solving the challenge
- Solving the challenge (command 2)
- The steps...
- The steps... (command 2)

## Tools

burpsuite, python

## Phases

### analysis: Solving the challenge

Obligatory meme: Now when I opened the link I saw the following: Oh? Any idea how we could specify what browser we are using? Try pressing Ctrl+Shift+I and navigating to the Network tab, hit reload and look at the Request Headers field after clicking on mercury.picoctf.net on the left:

Documented artifact:
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9
Accept-Encoding: gzip, deflate
Accept-Language: en-US,en;q=0.9,cs;q=0.8
Cache-Control: max-age=0
Connection: keep-alive
Cookie: name=18
Host: mercury.picoctf.net:52362
sec-gpc: 1
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36

### analysis: Solving the challenge (command 2)

Obligatory meme: Now when I opened the link I saw the following: Oh? Any idea how we could specify what browser we are using? Try pressing Ctrl+Shift+I and navigating to the Network tab, hit reload and look at the Request Headers field after clicking on mercury.picoctf.net on the left:

```py
import requests

url = 'http://mercury.picoctf.net:52362'

params = { 'User-Agent' : 'PicoBrowser' }

r = requests.get(url, params=params)

print(r.text)
```

### analysis: The steps...

After forwarding the request with User-Agent: PicoBrowser a new response! (in text from now on)

Documented artifact:
User-Agent: PicoBrowser
DNT: 1
Referer: mercury.picoctf.net:52362
Date: 2018

**Expected:** I don't trust users visiting from another site
...
User-Agent: PicoBrowser
Referer: mercury.picoctf.net:52362
...
Sorry, this site only worked in 2018.
...
User-Agent: PicoBrowser
Referer: mercury.picoctf.net:52362
Date: 2018
...
I don't trust users who can be tracked.
...
This website is only for people from Sweden.
...
You're in Sweden but you don't speak Swedish?

### analysis: The steps... (command 2)

After forwarding the request with User-Agent: PicoBrowser a new response! (in text from now on)

Documented artifact:
Host: mercury.picoctf.net:52362
User-Agent: PicoBrowser
DNT: 1
Referer: mercury.picoctf.net:52362
Date: 2018
X-Forwarded-For: {target_ip}

**Expected:** I don't trust users visiting from another site
...
User-Agent: PicoBrowser
Referer: mercury.picoctf.net:52362
...
Sorry, this site only worked in 2018.
...
User-Agent: PicoBrowser
Referer: mercury.picoctf.net:52362
Date: 2018
...
I don't trust users who can be tracked.
...
This website is only for people from Sweden.
...
You're in Sweden but you don't speak Swedish?

### analysis: The steps... (command 3)

After forwarding the request with User-Agent: PicoBrowser a new response! (in text from now on)

Documented artifact:
GET / HTTP/1.1
Host: mercury.picoctf.net:52362
Host: mercury.picoctf.net:52362
User-Agent: PicoBrowser
DNT: 1
Referer: mercury.picoctf.net:52362
Date: 2018
X-Forwarded-For: {target_ip}
Accept-Language: sv-SWE
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8
Accept-Language: en-US,en;q=0.5
Accept-Encoding: gzip, deflate
Connection: close
Upgrade-Insecure-Requests: 1
Cache-Control: max-age=0

**Expected:** I don't trust users visiting from another site
...
User-Agent: PicoBrowser
Referer: mercury.picoctf.net:52362
...
Sorry, this site only worked in 2018.
...
User-Agent: PicoBrowser
Referer: mercury.picoctf.net:52362
Date: 2018
...
I don't trust users who can be tracked.
...
This website is only for people from Sweden.
...
You're in Sweden but you don't speak Swedish?

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `Who_are_you/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Who_are_you/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

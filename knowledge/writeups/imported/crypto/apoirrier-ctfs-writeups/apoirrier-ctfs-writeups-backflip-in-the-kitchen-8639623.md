# Backflip in the kitchen

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DDD3911FE2E4083D`
> Repository: apoirrier/CTFs-writeups
> Original path: SharkyCTF2020/Crypto/Backflip.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Crypto/Backflip.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** SharkyCTF 2020
**Difficulty:** 

## Description

Let's connect to the website. We can see a login page, so we create an account and connect. Here we can see some information about the account I just created: the username is mirrored by the webpage, we are given an ID and we are not administrator. When trying to connect to the admin panel, we get back a message: Hello a. I'm sorry but you are not allowed to see what's in there. peace..

## Concept

Reproduce the documented solution for Backflip in the kitchen and recover the flag.

## Objective

Reproduce the documented solution for Backflip in the kitchen and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)

## Tools

python

## Phases

### exploitation: Solution

This is a crypto challenge, but let's first do some recon on the website. In the inspector, we look at the source, the console, the network tab and the cookies. We see some interesting cookies: So we have an authentication token which is base64 encoded, and a debug cookie. Let's change the debug cookie to true. The only difference is a new script that appears in the source: From the challenge description, I suppose the authentication token is encrypted with AES-CBC) on 128 bits. My first reflex

Documented artifact:
console.log({"id":35,"is_admin":0,"username":"a"});

**Expected:** BAD TOKEN, CAN'T PARSE YOU! YOU MEAN TOKEN! BAD TOKEN!

**Fallback:** when flipping a bit in the token, I get back a message: However the padding oracle attack fails, because this same error seems to happen even if the padding is correct, but the message cannot be interpreted correctly.

### exploitation: Solution (command 2)

This is a crypto challenge, but let's first do some recon on the website. In the inspector, we look at the source, the console, the network tab and the cookies. We see some interesting cookies: So we have an authentication token which is base64 encoded, and a debug cookie. Let's change the debug cookie to true. The only difference is a new script that appears in the source: From the challenge description, I suppose the authentication token is encrypted with AES-CBC) on 128 bits. My first reflex

```python
import requests
import base64

headers = {'Connection': 'keep-alive',
           'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
           'Referer': 'http://backflip_in_the_kitchen.sharkyctf.xyz/profile.php',
           'Accept-Language': 'fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7'}
cookie = '__cfduid=d57e98170590f77513cc4f724563e25f21588589993; authentication_token={}; debug=true'

original_token = "DZ3JHpol2RuyOEw96bEk6gd%2FIFHN4wfEKEMGLzn%2Fgyd6FTQZU4Y5uoBpuck7Ccru22VLVo8tbHOpAKx5Z%2FrKoQ%3D%3D"
decoded_token = base64.b64decode(original_token.replace("%2F", "/").replace("%3D", "="))

msg = '{id:83,is_admin:1,username:"a"}'

def send(token):
    encoded_token = base64.b64encode(token).decode()
    encoded_token = encoded_token.replace("+", "%2B").replace("=", "%3D").replace("/", "%2F")
    headers['Cookie'] = cookie.format(encoded_token)
    r = requests.get('http://backflip_in_the_kitchen.sharkyctf.xyz/admin.php', headers=headers)
    print(r.text)

def replace(token, pos, a, b):
    return token[:pos] + bytes([decoded_token[pos] ^ ord(a) ^ ord(b)]) + token[pos+1:] 

orig_string = 'd":35,"is_ad'
new_string = 's_admin":1,"'
for i in range(len(new_string)):
    decoded_token = replace(decoded_token, 3+i, orig_string[i], new_string[i])

send(decoded_token)
```

**Expected:** BAD TOKEN, CAN'T PARSE YOU! YOU MEAN TOKEN! BAD TOKEN!

**Fallback:** when flipping a bit in the token, I get back a message: However the padding oracle attack fails, because this same error seems to happen even if the padding is correct, but the message cannot be interpreted correctly.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `SharkyCTF2020/Crypto/Backflip.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Crypto/Backflip.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

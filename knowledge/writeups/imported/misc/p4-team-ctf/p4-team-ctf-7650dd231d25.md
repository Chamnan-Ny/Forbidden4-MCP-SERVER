# crypto 100 simple

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-13CB43FF4131D49E`
> Repository: p4-team/ctf
> Original path: 2015-10-18-hitcon/crypto_100_simple/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-18-hitcon/crypto_100_simple/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2015 10 18 Hitcon
**Difficulty:** 

## Description

Become admin! http://{target_ip}:51913 simple-01018f60e497b8180d6c92237e2b3a67.rb

## Concept

Become admin! http://{target_ip}:51913 simple-01018f60e497b8180d6c92237e2b3a67.rb

## Objective

Reproduce the documented solution for crypto 100 simple and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL
- ENG version

## Tools

python

## Phases

### analysis: PL

ENG Możemy wykonać HTTP GET oraz POST do podanej usługi. POST szyfruje JSONa złożonego z podanego loginu oraz hasła 128-bitowym AESem w trybie CFB. GET deszyfruje go i sprawdza czy JSON ma pole 'admin': true. Jeżeli tak, to podaje nam flagę. Klucz AESa jest stały i prywatny, a IV generowany losowo i przypinany do ciphertekstu. Tryb CFB nasz ciphertekst generuje w blokach xorując zaszyfrowany klucz z naszą wiadomością. Używa w tym procesie obecny blok do zaszyfrowania następnego. Oznacza to, że n

```python
import requests
import urllib2

response = requests.post('http://{target_ip}:51913/', data={'username': 'aaa', 'password': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbb'}, allow_redirects=False)
cookie = urllib2.unquote(response.cookies['auth'])

source = 'bbbbbbbbbbbb","db":"hitcon-ctf"}'
target = 'bbb","admin":true}              '

def xor(x, y):
    return ''.join(chr(ord(c1) ^ ord(c2)) for c1, c2 in zip(x, y))

key = xor(cookie[-len(source):], source)
payload = cookie[:-len(source)] + xor(key, target)[:-14]

response = requests.get('http://{target_ip}:51913/', cookies={'auth': urllib2.quote(payload)})
print response.content
```

### analysis: ENG version

We can do a HTTP GET and POST to the provided service. POST encrypts a JSON of provided "username" and "password" with a 128-bit AES in CFB mode. GET decrypts it and if the JSON has a 'admin': true field it gives us the flag. Key for the AES is constant and private while IV is randomly generated and prepended to the ciphertext. CFB mode produces ciphertext in blocks by xoring the encrypted key with a plaintext. It also uses part of the current block to encrypt the next. So that means that we can

```python
import requests
import urllib2

response = requests.post('http://{target_ip}:51913/', data={'username': 'aaa', 'password': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbb'}, allow_redirects=False)
cookie = urllib2.unquote(response.cookies['auth'])

source = 'bbbbbbbbbbbb","db":"hitcon-ctf"}'
target = 'bbb","admin":true}              '

def xor(x, y):
    return ''.join(chr(ord(c1) ^ ord(c2)) for c1, c2 in zip(x, y))

key = xor(cookie[-len(source):], source)
payload = cookie[:-len(source)] + xor(key, target)[:-14]

response = requests.get('http://{target_ip}:51913/', cookies={'auth': urllib2.quote(payload)})
print response.content
```

**Expected:** gives us the flag.

## Source

- Repository: `p4-team/ctf`
- Path: `2015-10-18-hitcon/crypto_100_simple/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-18-hitcon/crypto_100_simple/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

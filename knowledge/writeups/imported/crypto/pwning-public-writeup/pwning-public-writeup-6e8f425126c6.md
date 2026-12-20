# Oh My Raddit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B67673A2A71342D5`
> Repository: pwning/public-writeup
> Original path: hitcon2018/oh-my-raddit/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/oh-my-raddit/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Hitcon 2018
**Difficulty:** 

## Description

This is based on a real world case. If you get the crypto point, it can be sovled in 10 minutes! {target_ip}

## Concept

This is based on a real world case. If you get the crypto point, it can be sovled in 10 minutes! {target_ip}

## Objective

Reproduce the documented solution for Oh My Raddit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

python, strings, file, hashcat, pycryptodome

## Phases

### exploitation: Solution

All of the links on the page are of the form where the s parameter is different hex strings. By inspecting many of the links on the page, we find that the length is always divisible by 16 characters. If we try modifying a single character of the paramter, we tend to get the default response (serve /) if we edit any of the last 16 characters or so, and error responses if we modify earlier characters. This indicates that the parameter is probably encrypted and ends with padding bytes that we are b

Documented artifact:
50 million Facebook accounts owned

### exploitation: Solution (command 2)

All of the links on the page are of the form where the s parameter is different hex strings. By inspecting many of the links on the page, we find that the length is always divisible by 16 characters. If we try modifying a single character of the paramter, we tend to get the default response (serve /) if we edit any of the last 16 characters or so, and error responses if we modify earlier characters. This indicates that the parameter is probably encrypted and ends with padding bytes that we are b

```text
# coding: UTF-8
import os
import web
import urllib
import urlparse
from Crypto.Cipher import DES

web.config.debug = False
ENCRPYTION_KEY = 'megnnaro'

urls = (
    '/', 'index'
)
app = web.application(urls, globals())
db = web.database(dbn='sqlite', db='db.db')

def encrypt(s):
    length = DES.block_size - (len(s) % DES.block_size)
    s = s + chr(length)*length

    cipher = DES.new(ENCRPYTION_KEY, DES.MODE_ECB)
    return cipher.encrypt(s).encode('hex')

def decrypt(s):
    try:
        data = s.decode('hex')
        cipher = DES.new(ENCRPYTION_KEY, DES.MODE_ECB)

        data = cipher.decrypt(data)
        data = data[:-ord(data[-1])]
        return dict(urlparse.parse_qsl(data))
    except Exception as e:
        print e.message
        return {}

def get_posts(limit=None):
    records = []
    for i in db.select('posts', limit=limit, order='ups desc'):
        tmp = {
            'm': 'r',
            't': i.title.encode('utf-8', 'ignore'),
            'u': i.id,
        }
        tmp['param'] = encrypt(urllib.urlencode(tmp))
        tmp['ups'] = i.ups
        if i.file:
            tmp['file'] = encrypt(urllib.urlencode({'m': 'd', 'f': i.file}))
        else:
            tmp['file'] = ''

        records.append( tmp )
    return records

def get_urls():
    urls = []
    for i in [10, 100, 1000]:
        data = {
            'm': 'p',
            'l': i
        }
        urls.append( encrypt(urllib.urlencode(data)) )
    return urls

class index:
    def GET(self):
        s = web.input().get('s')
        if not s:
            return web.template.frender('templates/index.html')(get_posts(), get_urls())
        else:
            s = decrypt(s)
            method = s.get('m', '')
            if method and method not in list('rdp'):
                return 'param error'
            if method == 'r':
                uid = s.get('u')
                record = db.select('posts', where='id=$id', vars={'id': uid}).first()
                if record:
                    raise web.seeother(record.url)
                else:
                    return 'not found'
            elif method == 'd':
                file = s.get('f')
                if not os.path.exists(file):
                    return 'not found'
                name = os.path.basename(file)
                web.header('Content-Disposition', 'attachment; filename=%s' % name)
                web.header('Content-Type', 'application/pdf')
                with open(file, 'rb') as fp:
                    data = fp.read()
                return data
            elif method == 'p':
                limit = s.get('l')
                return web.template.frender('templates/index.html')(get_posts(limit), get_urls())
            else:
                return web.template.frender('templates/index.html')(get_posts(), get_urls())

if __name__ == "__main__":
    app.run()
```

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2018/oh-my-raddit/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/oh-my-raddit/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9431CA3144D6459B`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/xss-cross-site-scripting/iframes-in-xss-and-csp.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xss-cross-site-scripting/iframes-in-xss-and-csp.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

There are 3 ways to indicate the content of an iframed page: Via src indicating an URL (the URL may be cross origin or same origin) Via src indicating the content using the data: protocol Via srcdoc indicating the content Accesing Parent & Child vars If you access the previous html via a http server (like python3 -m http.server) you will notice that all the scripts will be executed (as there is no CSP preventing it)., the parent won’t be able to access the secret var inside any iframe and only the iframes if2 & if3 (which are considered to be same-site) can access the secret in the original window.\ Note how if4 is considered to have null origin.

## Concept

There are 3 ways to indicate the content of an iframed page: Via src indicating an URL (the URL may be cross origin or same origin) Via src indicating the content using the data: protocol Via srcdoc indicating the content Accesing Parent & Child vars If you access the previous html via a http server (like python3 -m http.server) you will notice that all the scripts will be executed (as there is no CSP preventing it)., the parent won’t be able to access the secret var inside any iframe and only the iframes if2 & if3 (which are considered to be same-site) can access the secret in the original window.\ Note how if4 is considered to have null origin.

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Iframes in XSS
- Iframes in XSS (command 2)
- Iframes with CSP
- Iframes with CSP (command 2)

## Tools

python, file

## Phases

### analysis: Iframes in XSS

There are 3 ways to indicate the content of an iframed page: Via src indicating an URL (the URL may be cross origin or same origin) Via src indicating the content using the data: protocol Via srcdoc indicating the content Accesing Parent & Child vars If you access the previous html via a http server (like python3 -m http.server) you will notice that all the scripts will be executed (as there is no CSP preventing it)., the parent won’t be able to access the secret var inside any iframe and only t

### analysis: Iframes in XSS (command 2)

There are 3 ways to indicate the content of an iframed page: Via src indicating an URL (the URL may be cross origin or same origin) Via src indicating the content using the data: protocol Via srcdoc indicating the content Accesing Parent & Child vars If you access the previous html via a http server (like python3 -m http.server) you will notice that all the scripts will be executed (as there is no CSP preventing it)., the parent won’t be able to access the secret var inside any iframe and only t

Documented artifact:
content of child.html

### analysis: Iframes with CSP

{% hint style="info" %} Please, note how in the following bypasses the response to the iframed page doesn't contain any CSP header that prevents JS execution. {% endhint %} The self value of script-src won’t allow the execution of the JS code using the data: protocol or the srcdoc attribute.\ However, even the none value of the CSP will allow the execution of the iframes that put a URL (complete or just the path) in the src attribute.\ Therefore it’s possible to bypass the CSP of a page with: No

### analysis: Iframes with CSP (command 2)

{% hint style="info" %} Please, note how in the following bypasses the response to the iframed page doesn't contain any CSP header that prevents JS execution. {% endhint %} The self value of script-src won’t allow the execution of the JS code using the data: protocol or the srcdoc attribute.\ However, even the none value of the CSP will allow the execution of the iframes that put a URL (complete or just the path) in the src attribute.\ Therefore it’s possible to bypass the CSP of a page with: No

```python
import flask
from flask import Flask
app = Flask(__name__)

@app.route("/")
def index():
 resp = flask.Response('

')
 resp.headers['Content-Security-Policy'] = "script-src 'self'"
 resp.headers['Set-Cookie'] = 'secret=<REDACTED_SECRET>'
 return resp

@app.route("/cookie_s.html")
def cookie_s():
 return "

"

if __name__ == "__main__":
 app.run()
```

### analysis: Iframe sandbox

The content within an iframe can be subjected to additional restrictions through the use of the sandbox attribute. By default, this attribute is not applied, meaning no restrictions are in place. When utilized, the sandbox attribute imposes several limitations: The content is treated as if it originates from a unique source. Any attempt to submit forms is blocked. Execution of scripts is prohibited. Access to certain APIs is disabled. It prevents links from interacting with other browsing contex

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/xss-cross-site-scripting/iframes-in-xss-and-csp.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xss-cross-site-scripting/iframes-in-xss-and-csp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

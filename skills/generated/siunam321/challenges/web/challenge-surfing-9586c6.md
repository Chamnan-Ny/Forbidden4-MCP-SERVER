---
id: challenge-surfing-9586c6
name: SURFING
description: Solved by: @siunam 42 solves / 356 points Author: @skyv3il Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆
category: web
triggers: [surfing, ssrf, tfc ctf 2024]
tools: [burpsuite, python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-fa0964f5634e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SURFING

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-fa0964f5634e.json` (`TECH-E13CBEF9D89A8B23`)
**Source validation:** `imported`

## When to use

- SURFING
- ssrf
- TFC CTF 2024

## Steps

### 1. Enumeration

Index page: In here, we can submit a URL with domain google.com. Let's try it! Hmm... The URL must starts with http://google.com/. Let's try again! Now we get response from http://google.com/! Burp Suite HTTP history: When we clicked the "Fetch Content" button, it'll sends a GET request to /get with parameter url. After that, the server will response back to us with the provided URL's content. Hmm... Basically what this web application does is send requests to the user's provided URL. It's also Documented artifact: The requested URL /.png was not found on this server.[...]

**Expected:** http://google.com/amp/s/example.com

### 2. Enumeration (command 2)

Index page: In here, we can submit a URL with domain google.com. Let's try it! Hmm... The URL must starts with http://google.com/. Let's try again! Now we get response from http://google.com/! Burp Suite HTTP history: When we clicked the "Fetch Content" button, it'll sends a GET request to /get with parameter url. After that, the server will response back to us with the provided URL's content. Hmm... Basically what this web application does is send requests to the user's provided URL. It's also Documented artifact:

**Expected:** http://google.com/amp/s/example.com

### 3. Enumeration (command 3)

Index page: In here, we can submit a URL with domain google.com. Let's try it! Hmm... The URL must starts with http://google.com/. Let's try again! Now we get response from http://google.com/! Burp Suite HTTP history: When we clicked the "Fetch Content" button, it'll sends a GET request to /get with parameter url. After that, the server will response back to us with the provided URL's content. Hmm... Basically what this web application does is send requests to the user's provided URL. It's also Documented artifact: http://googleads.g.doubleclick.net/pcs/click?adurl=http://example.com/

**Expected:** http://google.com/amp/s/example.com

### 4. Exploitation

Armed with above information, we can try to redirect the server's request to localhost:8000 via Google AMP open redirect: Huh? Google respond 404 to us? Oh, I forgot the server appends .png to our provided URL. To fix this, we can add a URI fragment (#, URL encoded: %23) at the end of the localhost's port: Now we're getting HTTP status code "500 INTERNAL SERVER ERROR"... To figure out why this weird behavior, we can setup our own HTTP server for testing. Setup a simple HTTP server using Python's

```bash
┌[siunam♥Mercury]-(~/ctf/TFC-CTF-2024/Web/SURFING)-[2024.08.04|22:11:44(HKT)]
└> python3 -m http.server 80
Serving HTTP on 0.0.0.0 port 80 (http://0.0.0.0:80/) ...
```

**Expected:** http://google.com/amp/s/localhost:8000 ... http://google.com/amp/s/localhost:8000/%23 ... ┌[siunam♥Mercury]-(~/ctf/TFC-CTF-2024/Web/SURFING)-[2024.08.04|22:11:44(HKT)] └> ngrok http 80 --scheme http [...] Forwarding http://cc7d-{REDACTED}.ngrok-free.app -> http://localhost:80 [...] ... ┌[siunam♥Mercury]-(~/ctf/TFC-CTF-2024/Web/SURFING)-[2024.08.04|22:17:58(HKT)] └> ngrok http 80 [...] Forwarding https://66ea-{REDACTED}.ngrok-free.app -> http://localhost:80 [...] ... [...] Serving HTTP on 0.0.0.0

### 5. Exploitation (command 2)

Armed with above information, we can try to redirect the server's request to localhost:8000 via Google AMP open redirect: Huh? Google respond 404 to us? Oh, I forgot the server appends .png to our provided URL. To fix this, we can add a URI fragment (#, URL encoded: %23) at the end of the localhost's port: Now we're getting HTTP status code "500 INTERNAL SERVER ERROR"... To figure out why this weird behavior, we can setup our own HTTP server for testing. Setup a simple HTTP server using Python's

```python
#!/usr/bin/env python3
from flask import Flask, redirect

app = Flask(__name__)

@app.route('/')
def indexRedirect():
    redirectUrl = 'http://localhost:8000/'
    return redirect(redirectUrl)

if __name__ == '__main__':
    app.run('0.0.0.0', port=80, debug=True)
```

**Expected:** http://google.com/amp/s/localhost:8000 ... http://google.com/amp/s/localhost:8000/%23 ... ┌[siunam♥Mercury]-(~/ctf/TFC-CTF-2024/Web/SURFING)-[2024.08.04|22:11:44(HKT)] └> ngrok http 80 --scheme http [...] Forwarding http://cc7d-{REDACTED}.ngrok-free.app -> http://localhost:80 [...] ... ┌[siunam♥Mercury]-(~/ctf/TFC-CTF-2024/Web/SURFING)-[2024.08.04|22:17:58(HKT)] └> ngrok http 80 [...] Forwarding https://66ea-{REDACTED}.ngrok-free.app -> http://localhost:80 [...] ... [...] Serving HTTP on 0.0.0.0

### 6. Exploitation (command 3)

Armed with above information, we can try to redirect the server's request to localhost:8000 via Google AMP open redirect: Huh? Google respond 404 to us? Oh, I forgot the server appends .png to our provided URL. To fix this, we can add a URI fragment (#, URL encoded: %23) at the end of the localhost's port: Now we're getting HTTP status code "500 INTERNAL SERVER ERROR"... To figure out why this weird behavior, we can setup our own HTTP server for testing. Setup a simple HTTP server using Python's Documented artifact: Admin Login Username: Password:

**Expected:** http://google.com/amp/s/localhost:8000 ... http://google.com/amp/s/localhost:8000/%23 ... ┌[siunam♥Mercury]-(~/ctf/TFC-CTF-2024/Web/SURFING)-[2024.08.04|22:11:44(HKT)] └> ngrok http 80 --scheme http [...] Forwarding http://cc7d-{REDACTED}.ngrok-free.app -> http://localhost:80 [...] ... ┌[siunam♥Mercury]-(~/ctf/TFC-CTF-2024/Web/SURFING)-[2024.08.04|22:17:58(HKT)] └> ngrok http 80 [...] Forwarding https://66ea-{REDACTED}.ngrok-free.app -> http://localhost:80 [...] ... [...] Serving HTTP on 0.0.0.0

## Placeholders to review

`TFC`, `SURFING`, `HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

---
id: challenge-knight-search-91548b
name: Knight Search
description: Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆ Challenge static score: 100
category: web
triggers: [knight search, ssrf, knightctf 2023, knight, search]
tools: [burpsuite, python, file, cyberchef]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-f51fd39bac8b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Knight Search

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-f51fd39bac8b.json` (`TECH-A3C9FEDA0EAF5B5B`)
**Source validation:** `imported`

## When to use

- Knight Search
- ssrf
- KnightCTF 2023

## Steps

### 1. Find the flag

Home page: According to the challenge's description, the web application's backend is using Flask framework, which is written in Python. Also, we can search files in the web application. View source page: When we clicked the submit button, it'll send a POST request to /home, with parameter filename. Whenever I deal with this searching files functions, I always will try Path Traversal/Directory Traversal , Local File Inclusion (LFI), Remote File Inclusion (RFI), Server-Side Request Forgery (SSTI)

```python
return render_template("index.html")

 
@app.route("/home", methods=['POST'])
def home():
    filename = urllib.parse.unquote(request.form['filename'])
    data = "Try Harder....."
    naughty = "../"
    if naughty not in filename:
        filename = urllib.parse.unquote(filename)
        if os.path.isfile(current_app.root_path + '/'+ filename):
```

**Expected:** [...] Ahhh.... Ahhh...... [...] ... [...] yooboi:x:1000:1000::/home/yooboi:/bin/sh

### 2. Find the flag (command 2)

Home page: According to the challenge's description, the web application's backend is using Flask framework, which is written in Python. Also, we can search files in the web application. View source page: When we clicked the submit button, it'll send a POST request to /home, with parameter filename. Whenever I deal with this searching files functions, I always will try Path Traversal/Directory Traversal , Local File Inclusion (LFI), Remote File Inclusion (RFI), Server-Side Request Forgery (SSTI)

```python
from flask import Flask, request, render_template, current_app
import os, urllib

app = Flask(__name__)

@app.route("/")

def start():
    return render_template("index.html")

@app.route("/home", methods=['POST'])
def home():
    filename = urllib.parse.unquote(request.form['filename'])
    data = "Try Harder....."
    naughty = "../"
    if naughty not in filename:
        filename = urllib.parse.unquote(filename)
    if os.path.isfile(current_app.root_path + '/'+ filename):
        with current_app.open_resource(filename) as f:
            data = f.read()
    return render_template("index.html", read = data)

@app.errorhandler(404)
def ahhhh(e):
    return render_template("ahhh.html")

if __name__ == "__main__":
 app.run(host='0.0.0.0', port=7777 , debug=True)
```

**Expected:** [...] Ahhh.... Ahhh...... [...] ... [...] yooboi:x:1000:1000::/home/yooboi:/bin/sh

### 3. Find the flag (command 3)

Home page: According to the challenge's description, the web application's backend is using Flask framework, which is written in Python. Also, we can search files in the web application. View source page: When we clicked the submit button, it'll send a POST request to /home, with parameter filename. Whenever I deal with this searching files functions, I always will try Path Traversal/Directory Traversal , Local File Inclusion (LFI), Remote File Inclusion (RFI), Server-Side Request Forgery (SSTI)

```bash
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Web/Knight-Search)-[2023.01.21|14:44:59(HKT)]
└> python3
Python 3.10.9 (main, Dec  7 2022, 13:47:07) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> print(0x0242ac110003)
2485377892355
```

**Expected:** [...] Ahhh.... Ahhh...... [...] ... [...] yooboi:x:1000:1000::/home/yooboi:/bin/sh

## Placeholders to review

`POST`, `HKT`, `GCC`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

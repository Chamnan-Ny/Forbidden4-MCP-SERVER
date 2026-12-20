# Knight Search

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3C9FEDA0EAF5B5B`
> Repository: siunam321/CTF-Writeups
> Original path: KnightCTF-2023/Web-API/Knight-Search/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/KnightCTF-2023/Web-API/Knight-Search/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** KnightCTF 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆ Challenge static score: 100

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆ Challenge static score: 100

## Objective

Reproduce the documented solution for Knight Search and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

burpsuite, python, file, cyberchef

## Phases

### flag_recovery: Find the flag

Home page: According to the challenge's description, the web application's backend is using Flask framework, which is written in Python. Also, we can search files in the web application. View source page: When we clicked the submit button, it'll send a POST request to /home, with parameter filename. Whenever I deal with this searching files functions, I always will try Path Traversal/Directory Traversal , Local File Inclusion (LFI), Remote File Inclusion (RFI), Server-Side Request Forgery (SSTI)

```py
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

**Expected:** [...]

    
        
            Ahhh....
            
            Ahhh......
            
        
    

[...]
...
[...]
yooboi:x:1000:1000::/home/yooboi:/bin/sh

### flag_recovery: Find the flag (command 2)

Home page: According to the challenge's description, the web application's backend is using Flask framework, which is written in Python. Also, we can search files in the web application. View source page: When we clicked the submit button, it'll send a POST request to /home, with parameter filename. Whenever I deal with this searching files functions, I always will try Path Traversal/Directory Traversal , Local File Inclusion (LFI), Remote File Inclusion (RFI), Server-Side Request Forgery (SSTI)

```py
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

**Expected:** [...]

    
        
            Ahhh....
            
            Ahhh......
            
        
    

[...]
...
[...]
yooboi:x:1000:1000::/home/yooboi:/bin/sh

### flag_recovery: Find the flag (command 3)

Home page: According to the challenge's description, the web application's backend is using Flask framework, which is written in Python. Also, we can search files in the web application. View source page: When we clicked the submit button, it'll send a POST request to /home, with parameter filename. Whenever I deal with this searching files functions, I always will try Path Traversal/Directory Traversal , Local File Inclusion (LFI), Remote File Inclusion (RFI), Server-Side Request Forgery (SSTI)

```bash
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Web/Knight-Search)-[2023.01.21|14:44:59(HKT)]
└> python3
Python 3.10.9 (main, Dec  7 2022, 13:47:07) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> print(0x0242ac110003)
2485377892355
```

**Expected:** [...]

    
        
            Ahhh....
            
            Ahhh......
            
        
    

[...]
...
[...]
yooboi:x:1000:1000::/home/yooboi:/bin/sh

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `KnightCTF-2023/Web-API/Knight-Search/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/KnightCTF-2023/Web-API/Knight-Search/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

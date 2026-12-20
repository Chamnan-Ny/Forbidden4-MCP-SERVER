# Flower CDN

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-078E6298F4F9ED8A`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Web/FlowerCDN/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Web/FlowerCDN/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

You are mandated to pentest this new CDN solution. To prove your exploitation, the company claims that it is impossible for you to reveal the name of its general manager, who is supposed to remain secret. It's up to you to find him. https://flowercdn.web.heroctf.fr Format : <REDACTED_FLAG> Author : Worty

## Concept

You are mandated to pentest this new CDN solution. To prove your exploitation, the company claims that it is impossible for you to reveal the name of its general manager, who is supposed to remain secret. It's up to you to find him. https://flowercdn.web.heroctf.fr Format : <REDACTED_FLAG> Author : Worty

## Objective

Reproduce the documented solution for Flower CDN and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

python, file

## Phases

### exploitation: Solve

We land on this website : So we register an account, and we land on the main page of the challenge : Next, we have two choices to add an image : From our local storage From a URL In this WriteUp, I will not use the upload from local storage because there isn't any vulnerabilities on it, the most interesting is the URL. So we can try to add a legit image (https://pbs.twimg.com/profile_images/1257438197149294596/EaA1JF_x_400x400.jpg) : Okay so it's just a basic CDN that store our image for us and

```bash
wfuzz -c -f sub-fighter -w subdomains-top1million-5000.txt -u 'https://flowercdn.hero' -H "Host: FUZZ.flowercdn.hero" --hw 34
********************************************************
* Wfuzz 3.1.0 - The Web Fuzzer                         *
********************************************************

Target: https://flowercdn.hero/
Total requests: 4989

=====================================================================
ID           Response   Lines    Word       Chars       Payload
=====================================================================

000002832:   401        14 L     54 W       475 Ch      "documentation"
```

### exploitation: Solve (command 2)

We land on this website : So we register an account, and we land on the main page of the challenge : Next, we have two choices to add an image : From our local storage From a URL In this WriteUp, I will not use the upload from local storage because there isn't any vulnerabilities on it, the most interesting is the URL. So we can try to add a legit image (https://pbs.twimg.com/profile_images/1257438197149294596/EaA1JF_x_400x400.jpg) : Okay so it's just a basic CDN that store our image for us and

```py
from flask import Flask, request
from time import sleep
from json import loads

employees = loads(open("employees.txt","r").read()) #todo : use ldap queries to recover users

app = Flask(__name__)
@app.route('/',methods=["GET"])
def index():
    return "Welcome to the internal employee search api. To use this service, please read the associated documentation on the associated private github repository."

@app.route('/search',methods=["GET"])
def search():
    if(request.args.get("name") and request.args.get("surname") and request.args.get("searchby")):
        if request.args.get("searchby") in ["name","surname"]:
            searchBy = request.args.get("searchby")
            for employee in employees:
                found = True
                for i in range(len(request.args[searchBy])):
                    if i >= len(employee[searchBy]): break
                    if(request.args[searchBy][i] == employee[searchBy][i]):
                        #we load this library from our modified python binary, so don't be afraid to not have this method, it is included in your workspace ;)
                        #moreover, we fix the log4j vulnerability and now we use a tool developed by google as third party, so no more RCE.
                        #todo: fix delay between this server and the logger of google, it's quite long and boring for big queries
                        send_search_to_logger(f"{ip} search for caracter {request.args[searchBy][i]}") 
                    else: 
                        found = False
                        break
            if(found):
                return f"Found an employee that match your research (potentially partially): {employees[0]['name']} {employees[0]['surname']}"
            else: return "Not found"
        else: return "Invalid value for parameter 'searchBy'"
    else: return "Missing parameter, please check the documentation."

app.run(host="0.0.0.0",port="80")
```

### exploitation: Solve (command 3)

We land on this website : So we register an account, and we land on the main page of the challenge : Next, we have two choices to add an image : From our local storage From a URL In this WriteUp, I will not use the upload from local storage because there isn't any vulnerabilities on it, the most interesting is the URL. So we can try to add a legit image (https://pbs.twimg.com/profile_images/1257438197149294596/EaA1JF_x_400x400.jpg) : Okay so it's just a basic CDN that store our image for us and

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Web/FlowerCDN/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Web/FlowerCDN/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

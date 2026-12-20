# Microservices

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2D2C559843A77C8E`
> Repository: siunam321/CTF-Writeups
> Original path: Grey-Cat-The-Flag-2023-Qualifiers/Web/Microservices/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Grey-Cat-The-Flag-2023-Qualifiers/Web/Microservices/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Grey Cat The Flag 2023 Qualifiers
**Difficulty:** 

## Description

58 solves / 50 points Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Concept

58 solves / 50 points Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Objective

Reproduce the documented solution for Microservices and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)
- Exploitation

## Tools

python, file, docker

## Phases

### enumeration: Enumeration

Home page: When we go to /, it renders "You are not an admin", "This website is under construction, only admins allowed.". Seems empty here. In this challenge, we can download a file: In docker-compose.yml, there are 3 services: Service admin and homepage have the ADMIN_COOKIE and FLAG environment variable. First, let's look at the homepage service. In /homepage/app.py, we can see there's only 1 / route: In here, it checks our cookie is matched to the admin one: Uhh... Nothing weird in here, as

```bash
┌[siunam♥earth]-(~/ctf/Grey-Cat-The-Flag-2023-Qualifiers/Web/Microservices)-[2023.05.19|23:15:25(HKT)]
└> file dist.zip
dist.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/Grey-Cat-The-Flag-2023-Qualifiers/Web/Microservices)-[2023.05.19|23:15:25(HKT)]
└> unzip dist.zip
Archive:  dist.zip
   creating: admin_page/
  inflating: admin_page/app.py
  inflating: admin_page/dockerfile
 extracting: admin_page/requirements.txt
   creating: gateway/
  inflating: gateway/app.py
  inflating: gateway/constant.py
  inflating: gateway/dockerfile
 extracting: gateway/requirements.txt
   creating: homepage/
  inflating: homepage/app.py
  inflating: homepage/dockerfile
 extracting: homepage/requirements.txt
   creating: homepage/templates/
  inflating: homepage/templates/base.html
  inflating: homepage/templates/flag.html
  inflating: homepage/templates/index.html
  inflating: docker-compose.yml
```

**Expected:** we see: The content-length and transfer-encoding is trying to prevent us doing HTTP Request Smuggling.

### enumeration: Enumeration (command 2)

Home page: When we go to /, it renders "You are not an admin", "This website is under construction, only admins allowed.". Seems empty here. In this challenge, we can download a file: In docker-compose.yml, there are 3 services: Service admin and homepage have the ADMIN_COOKIE and FLAG environment variable. First, let's look at the homepage service. In /homepage/app.py, we can see there's only 1 / route: In here, it checks our cookie is matched to the admin one: Uhh... Nothing weird in here, as

Documented artifact:
version: '3.7'

x-common-variables: &common-variables
   ADMIN_COOKIE: fake_cookie
   FLAG: <REDACTED_FLAG>

services:
  admin:
    build: ./admin_page
    container_name: admin_page
    environment:
       <<: *common-variables
    networks:
      - backend

  homepage:
    build: ./homepage
    container_name: home_page
    environment:
       <<: *common-variables
    networks:
      - backend
      

  gateway:
    build: ./gateway
    container_name: gateway
    ports:
      - 5004:80
    networks:
      - backend

networks:
  backend: {}

**Expected:** we see: The content-length and transfer-encoding is trying to prevent us doing HTTP Request Smuggling.

### enumeration: Enumeration (command 3)

Home page: When we go to /, it renders "You are not an admin", "This website is under construction, only admins allowed.". Seems empty here. In this challenge, we can download a file: In docker-compose.yml, there are 3 services: Service admin and homepage have the ADMIN_COOKIE and FLAG environment variable. First, let's look at the homepage service. In /homepage/app.py, we can see there's only 1 / route: In here, it checks our cookie is matched to the admin one: Uhh... Nothing weird in here, as

```python
from flask import Flask, request, render_template, Response, make_response
from dotenv import load_dotenv
import os

load_dotenv()
admin_cookie = os.environ.get("ADMIN_COOKIE", "FAKE_COOKIE")
FLAG = os.environ.get("FLAG", "<REDACTED_FLAG>")

app = Flask(__name__)

@app.route("/")
def homepage() -> Response:
    """The homepage for the app"""
    cookie = request.cookies.get("cookie", "Guest Pleb")

    # If admin, give flag
    if cookie == admin_cookie:
        return render_template("flag.html", flag=FLAG, user="admin")

    # Otherwise, render normal page
    response = make_response(render_template("index.html", user=cookie))
    response.set_cookie("cookie", cookie)
    return response

if __name__ == "__main__":
    app.run(debug=True)
```

**Expected:** we see: The content-length and transfer-encoding is trying to prevent us doing HTTP Request Smuggling.

### exploitation: Exploitation

After fumbling around, I recalled a YouTube video from PwnFunction, it's called: "HTTP Parameter Pollution Explained". Then, after some testing, I found that we can pollute the service GET parameter like /?service=admin_page&service=home_page, so that we can bypass this filter: Nice! We now can directly access to the admin page! Next, we need to provide the url GET parameter. To get the flag, we can add GET parameter url=http://home_page/. So, our full GET parameter is: Flag: grey{d0ubl3_ch3ck_y

```python
# Filter external parties who are not local
if requested_service == "admin_page":
    return {"message": "admin page is currently not a requested service"}
```

### exploitation: Exploitation (command 2)

After fumbling around, I recalled a YouTube video from PwnFunction, it's called: "HTTP Parameter Pollution Explained". Then, after some testing, I found that we can pollute the service GET parameter like /?service=admin_page&service=home_page, so that we can bypass this filter: Nice! We now can directly access to the admin page! Next, we need to provide the url GET parameter. To get the flag, we can add GET parameter url=http://home_page/. So, our full GET parameter is: Flag: grey{d0ubl3_ch3ck_y

Documented artifact:
/?service=admin_page&service=home_page&url=http://home_page/

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Grey-Cat-The-Flag-2023-Qualifiers/Web/Microservices/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Grey-Cat-The-Flag-2023-Qualifiers/Web/Microservices/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

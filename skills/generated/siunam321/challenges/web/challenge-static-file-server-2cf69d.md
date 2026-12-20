---
id: challenge-static-file-server-2cf69d
name: static file server
description: Solved by: @siunam 594 solves / 100 points Author: joseph Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [static file server, path_traversal, downunderctf 2023, static, file, server]
tools: [python, file, docker]
artifacts: [.png, .txt, .zip]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-bddb073ec5eb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# static file server

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-bddb073ec5eb.json` (`TECH-02C0C6D316522BD9`)
**Source validation:** `imported`

## When to use

- static file server
- path_traversal
- DownUnderCTF 2023

## Steps

### 1. Enumeration

Home page: In here, we can view 2 static files: /files/ductf.png and /files/not_the_flag.txt: In this challenge, we can download a file: Dockerfile: This Docker builder script file will copy the flag.txt to /. app.py: In this web application, it's using Python's aiohttp asynchronous HTTP Client/Server. In the /files static route, the follow_symlinks is set to True. According to aiohttp documentation and the source code, it doesn't prevent path traversal.

```bash
┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/web/static-file-server)-[2023.09.03|19:14:54(HKT)]
└> file static-file-server.zip
static-file-server.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/web/static-file-server)-[2023.09.03|19:14:55(HKT)]
└> unzip static-file-server.zip
Archive:  static-file-server.zip
   creating: static-file-server/
  inflating: static-file-server/app.py
  inflating: static-file-server/Dockerfile
   creating: static-file-server/files/
  inflating: static-file-server/files/not_the_flag.txt
  inflating: static-file-server/files/ductf.png
```

### 2. Enumeration (command 2)

Home page: In here, we can view 2 static files: /files/ductf.png and /files/not_the_flag.txt: In this challenge, we can download a file: Dockerfile: This Docker builder script file will copy the flag.txt to /. app.py: In this web application, it's using Python's aiohttp asynchronous HTTP Client/Server. In the /files static route, the follow_symlinks is set to True. According to aiohttp documentation and the source code, it doesn't prevent path traversal.

```bash
FROM python:3.10

WORKDIR /app
COPY app.py .
COPY flag.txt /flag.txt
COPY files/ files/

RUN pip3 install aiohttp

RUN /usr/sbin/useradd --no-create-home -u 1000 ctf
USER ctf

CMD ["python3", "app.py"]
```

### 3. Enumeration (command 3)

Home page: In here, we can view 2 static files: /files/ductf.png and /files/not_the_flag.txt: In this challenge, we can download a file: Dockerfile: This Docker builder script file will copy the flag.txt to /. app.py: In this web application, it's using Python's aiohttp asynchronous HTTP Client/Server. In the /files static route, the follow_symlinks is set to True. According to aiohttp documentation and the source code, it doesn't prevent path traversal.

```python
from aiohttp import web

async def index(request):
    return web.Response(body='''
        static file server
        Here are some files:
        
            
            not the flag
        
    ''', content_type='text/html', status=200)

app = web.Application()
app.add_routes([
    web.get('/', index),

    # this is handled by https://github.com/aio-libs/aiohttp/blob/v3.8.5/aiohttp/web_urldispatcher.py#L654-L690
    web.static('/files', './files', follow_symlinks=True)
])
web.run_app(app)
```

## Placeholders to review

`HKT`, `FROM`, `WORKDIR`, `COPY`, `RUN`, `CMD`, `L654`, `L690`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

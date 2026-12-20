# static file server

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-02C0C6D316522BD9`
> Repository: siunam321/CTF-Writeups
> Original path: DownUnderCTF-2023/web/static-file-server/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2023/web/static-file-server/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** DownUnderCTF 2023
**Difficulty:** 

## Description

Solved by: @siunam 594 solves / 100 points Author: joseph Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Solved by: @siunam 594 solves / 100 points Author: joseph Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for static file server and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)

## Tools

python, file, docker

## Phases

### enumeration: Enumeration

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

### enumeration: Enumeration (command 2)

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

### enumeration: Enumeration (command 3)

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

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `DownUnderCTF-2023/web/static-file-server/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2023/web/static-file-server/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

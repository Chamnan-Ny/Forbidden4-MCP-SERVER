# sodium

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1E1228B13B0912A9`
> Repository: siunam321/CTF-Writeups
> Original path: DownUnderCTF-2025/web/sodium/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2025/web/sodium/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** DownUnderCTF 2025
**Difficulty:** 

## Description

Contributor: @siunam 22 solves / 304 points Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Concept

Contributor: @siunam 22 solves / 304 points Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Objective

Reproduce the documented solution for sodium and recover the flag.

## Prerequisites

- Install: apt install -y nginx libadns1-dev && \; pip3 install h11==0.15.0 Flask==2.3.3 Flask-SQLAlchemy==3.1.1 requests==2.31.0 python-dotenv==1.1.0

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Source Code Review
- Source Code Review (command 2)
- Source Code Review (command 3)
- Service "Public Website"

## Tools

wget, python, strings, file, docker

## Phases

### exploitation: Source Code Review

In this challenge, we can download a file: After reading the source code a little bit, we can know that: It uses reverse proxy Pound to proxy requests to different HTTP servers It hosts 3 HTTP servers/services, which are Nginx, Python Flask WSGI web application, and a custom RPC (Remote Procedure Call) service In src/src/Dockerfile, we can see that Pound's version is 4.15: At the time of this writeup, the latest version is 4.16, which means version 4.15 might have some vulnerabilities. If we go

```bash
# Configure Pound
WORKDIR /tmp
RUN wget https://github.com/graygnuorg/pound/releases/download/v4.15/pound-4.15.tar.gz && \
    tar -xzf pound-4.15.tar.gz && \
    cd pound* &&\
    ./configure && \
    make && \
    make install && \
    cd .. && rm -rf pound*
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2025/web/sodium)-[2025.07.22|15:52:49(HKT)]
└> file src.zip 
src.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2025/web/sodium)-[2025.07.22|15:52:51(HKT)]
└> unzip src.zip
Archive:  src.zip
   creating: src/
   creating: src/src/
  inflating: src/src/Dockerfile      
   creating: src/src/rpc_service/
  inflating: src/src/rpc_service/server.py  
 extracting: src/src/rpc_service/.env  
  [...]
  inflating: src/src/conf/default.conf  
  inflating: src/src/init.sh         
  inflating: src/docker-compose.yml
...
[...]
ListenHTTP
    Address 0.0.0.0
    Port    80
End
[...]

### exploitation: Source Code Review (command 2)

In this challenge, we can download a file: After reading the source code a little bit, we can know that: It uses reverse proxy Pound to proxy requests to different HTTP servers It hosts 3 HTTP servers/services, which are Nginx, Python Flask WSGI web application, and a custom RPC (Remote Procedure Call) service In src/src/Dockerfile, we can see that Pound's version is 4.15: At the time of this writeup, the latest version is 4.16, which means version 4.15 might have some vulnerabilities. If we go

```bash
COPY conf/pound.cfg /usr/local/etc/pound.cfg
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2025/web/sodium)-[2025.07.22|15:52:49(HKT)]
└> file src.zip 
src.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2025/web/sodium)-[2025.07.22|15:52:51(HKT)]
└> unzip src.zip
Archive:  src.zip
   creating: src/
   creating: src/src/
  inflating: src/src/Dockerfile      
   creating: src/src/rpc_service/
  inflating: src/src/rpc_service/server.py  
 extracting: src/src/rpc_service/.env  
  [...]
  inflating: src/src/conf/default.conf  
  inflating: src/src/init.sh         
  inflating: src/docker-compose.yml
...
[...]
ListenHTTP
    Address 0.0.0.0
    Port    80
End
[...]

### exploitation: Source Code Review (command 3)

In this challenge, we can download a file: After reading the source code a little bit, we can know that: It uses reverse proxy Pound to proxy requests to different HTTP servers It hosts 3 HTTP servers/services, which are Nginx, Python Flask WSGI web application, and a custom RPC (Remote Procedure Call) service In src/src/Dockerfile, we can see that Pound's version is 4.15: At the time of this writeup, the latest version is 4.16, which means version 4.15 might have some vulnerabilities. If we go

Documented artifact:
Service "RPC Service"
    Host "dev.rpc-service.ductf"
    BackEnd
        Address 127.0.0.1
        Port    8081
    End
End

Service "Domain Scanner"
    Host "dev.customer.ductf"
    BackEnd
        Address 127.0.0.1
        Port    5000
    End
End

Service "Public Website"
    Host -re ".*"
    BackEnd
        Address 127.0.0.1
        Port    8080
    End
End

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2025/web/sodium)-[2025.07.22|15:52:49(HKT)]
└> file src.zip 
src.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2025/web/sodium)-[2025.07.22|15:52:51(HKT)]
└> unzip src.zip
Archive:  src.zip
   creating: src/
   creating: src/src/
  inflating: src/src/Dockerfile      
   creating: src/src/rpc_service/
  inflating: src/src/rpc_service/server.py  
 extracting: src/src/rpc_service/.env  
  [...]
  inflating: src/src/conf/default.conf  
  inflating: src/src/init.sh         
  inflating: src/docker-compose.yml
...
[...]
ListenHTTP
    Address 0.0.0.0
    Port    80
End
[...]

### analysis: Service "Public Website"

In src/src/Dockerfile, it copies Nginx's config file from conf/default.conf to /etc/nginx/conf.d/default.conf, as well as copies the public directory to /usr/share/nginx/html/: In the config file, all requests to the root URL (/) will serve files from /usr/share/nginx/html: Which are the files in the public directory: Well... They are just static HTML files. Nothing interesting. Therefore, we can rule out this Nginx server, as it's useless to us.

```bash
COPY conf/default.conf /etc/nginx/conf.d/default.conf
COPY public/ /usr/share/nginx/html/
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2025/web/sodium/src)-[2025.07.22|16:41:01(HKT)]
└> ls -lah src/public/
total 44K
drwxr-xr-x 2 siunam siunam 4.0K Jul  8 16:31 .
drwxr-xr-x 6 siunam siunam 4.0K Jul  8 19:12 ..
-rw-r--r-- 1 siunam siunam 3.8K Jul  8 16:31 aboutus.html
-rw-r--r-- 1 siunam siunam 3.5K Jul  8 16:31 careers.html
-rw-r--r-- 1 siunam siunam 4.0K Jul  8 16:31 contactus.html
-rw-r--r-- 1 siunam siunam 5.6K Jul  8 16:31 index.html
-rw-r--r-- 1 siunam siunam 3.8K Jul  8 16:31 privacy.html
-rw-r--r-- 1 siunam siunam 4.2K Jul  8 16:31 services.html
-rw-r--r-- 1 siunam siunam 3.8K Jul  8 16:31 terms.html

### analysis: Service "Public Website" (command 2)

In src/src/Dockerfile, it copies Nginx's config file from conf/default.conf to /etc/nginx/conf.d/default.conf, as well as copies the public directory to /usr/share/nginx/html/: In the config file, all requests to the root URL (/) will serve files from /usr/share/nginx/html: Which are the files in the public directory: Well... They are just static HTML files. Nothing interesting. Therefore, we can rule out this Nginx server, as it's useless to us.

Documented artifact:
server {
    listen       8080;
    server_name  localhost;

    location / {
        root   /usr/share/nginx/html;
        index  index.html index.htm;
    }

    error_page   500 502 503 504  /50x.html;
    location = /50x.html {
        root   /usr/share/nginx/html;
    }
}

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2025/web/sodium/src)-[2025.07.22|16:41:01(HKT)]
└> ls -lah src/public/
total 44K
drwxr-xr-x 2 siunam siunam 4.0K Jul  8 16:31 .
drwxr-xr-x 6 siunam siunam 4.0K Jul  8 19:12 ..
-rw-r--r-- 1 siunam siunam 3.8K Jul  8 16:31 aboutus.html
-rw-r--r-- 1 siunam siunam 3.5K Jul  8 16:31 careers.html
-rw-r--r-- 1 siunam siunam 4.0K Jul  8 16:31 contactus.html
-rw-r--r-- 1 siunam siunam 5.6K Jul  8 16:31 index.html
-rw-r--r-- 1 siunam siunam 3.8K Jul  8 16:31 privacy.html
-rw-r--r-- 1 siunam siunam 4.2K Jul  8 16:31 services.html
-rw-r--r-- 1 siunam siunam 3.8K Jul  8 16:31 terms.html

### analysis: Service "RPC Service"

In src/src/rpc_service/server.py, we can see the RPC service's logic. Right off the bat, we can see that the flag is loaded from the environment variable FLAG, in which library dotenv parses the src/src/rpc_service/.env file: In the first few lines of this Python script, we can also see this weird comment: As the comment said, this RPC service uses library h11 to handle different HTTP/1.1 requests. Let's read this RPC service's logic! First, when the script runs, it'll call function serve, which

```python
# Proof of concept RPC service using h11 for HTTP/1.1 handling for ticket [TICKET-1337]
# [...]
```

**Expected:** [...]
import dotenv
import os
[...]
dotenv.load_dotenv("./.env")
[...]
FLAG = os.getenv("FLAG")
...
import socket
[...]
def serve():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind(("0.0.0.0", 8081))
    sock.listen(5)
    logger.info("[*] RPC backend listening on port 8081")

    while True:
        [...]

if __name__ == "__main__":
    serve()
...
import h11
[...]
def serve():
    [...]
    while True:
        [...]
        conn_state = h11.Connection(h11.SERVER)
        [...]
        try:
            while True:
                data = conn.recv(4096)
                [...]
                conn_state.receive_data(data)

                while True:
                    [...]
...
import h11
[...]
def serve():
    [...]
    while True:
        [...]
        try:
            while True:
                [...]
                while True:
                    try:
                        event = conn_state.next_event()
                    except Exception as e:
                        [...]

                    if isinstance(event, h11.Request):
                        handle_request(conn, conn_state, event)
                    [...]
...
def handle_request(conn,

### analysis: Service "RPC Service" (command 2)

In src/src/rpc_service/server.py, we can see the RPC service's logic. Right off the bat, we can see that the flag is loaded from the environment variable FLAG, in which library dotenv parses the src/src/rpc_service/.env file: In the first few lines of this Python script, we can also see this weird comment: As the comment said, this RPC service uses library h11 to handle different HTTP/1.1 requests. Let's read this RPC service's logic! First, when the script runs, it'll call function serve, which

```python
def get_logs():
    """If debug logs are requested with for the stats page, can become noisy though"""
    debug_logs = open("debug.log", "r").readlines()
    logs = "\nServer Debug Logs"
    logs += "\n".join([line.rstrip() for line in debug_logs])
    return logs
```

**Expected:** [...]
import dotenv
import os
[...]
dotenv.load_dotenv("./.env")
[...]
FLAG = os.getenv("FLAG")
...
import socket
[...]
def serve():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind(("0.0.0.0", 8081))
    sock.listen(5)
    logger.info("[*] RPC backend listening on port 8081")

    while True:
        [...]

if __name__ == "__main__":
    serve()
...
import h11
[...]
def serve():
    [...]
    while True:
        [...]
        conn_state = h11.Connection(h11.SERVER)
        [...]
        try:
            while True:
                data = conn.recv(4096)
                [...]
                conn_state.receive_data(data)

                while True:
                    [...]
...
import h11
[...]
def serve():
    [...]
    while True:
        [...]
        try:
            while True:
                [...]
                while True:
                    try:
                        event = conn_state.next_event()
                    except Exception as e:
                        [...]

                    if isinstance(event, h11.Request):
                        handle_request(conn, conn_state, event)
                    [...]
...
def handle_request(conn,

### analysis: Service "RPC Service" (command 3)

In src/src/rpc_service/server.py, we can see the RPC service's logic. Right off the bat, we can see that the flag is loaded from the environment variable FLAG, in which library dotenv parses the src/src/rpc_service/.env file: In the first few lines of this Python script, we can also see this weird comment: As the comment said, this RPC service uses library h11 to handle different HTTP/1.1 requests. Let's read this RPC service's logic! First, when the script runs, it'll call function serve, which

```python
ENV = os.getenv("ENV", "production").lower()
LOG_LEVEL = logging.DEBUG if ENV == "debug" else logging.ERROR
LOG_FORMAT = '[%(asctime)s] %(levelname)s: %(message)s' if ENV == "debug" else '[%(asctime)s] %(message)s'
logging.basicConfig(level=LOG_LEVEL, format=LOG_FORMAT, handlers=[ logging.FileHandler("debug.log"), logging.StreamHandler()])
```

**Expected:** [...]
import dotenv
import os
[...]
dotenv.load_dotenv("./.env")
[...]
FLAG = os.getenv("FLAG")
...
import socket
[...]
def serve():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind(("0.0.0.0", 8081))
    sock.listen(5)
    logger.info("[*] RPC backend listening on port 8081")

    while True:
        [...]

if __name__ == "__main__":
    serve()
...
import h11
[...]
def serve():
    [...]
    while True:
        [...]
        conn_state = h11.Connection(h11.SERVER)
        [...]
        try:
            while True:
                data = conn.recv(4096)
                [...]
                conn_state.receive_data(data)

                while True:
                    [...]
...
import h11
[...]
def serve():
    [...]
    while True:
        [...]
        try:
            while True:
                [...]
                while True:
                    try:
                        event = conn_state.next_event()
                    except Exception as e:
                        [...]

                    if isinstance(event, h11.Request):
                        handle_request(conn, conn_state, event)
                    [...]
...
def handle_request(conn,

### recon: Service "Domain Scanner"

If we search for that variable, we'll find that the Python Flask web application has that, and it's in src/src/customer_app/app/routes.py: However, this AUTHENTICATION_KEY is never used. In POST route /, it'll send a GET request to a URL using urlopen from urllib.request. The URL is from our POST parameter url: After that, it'll render the response body in template result.html: result.html: Therefore, the response body will be displayed/reflected in the template. But before it opens our given UR

```bash
FROM python:3.11.3-bullseye
```

**Expected:** import os
[...]
AUTHENTICATION_KEY = os.environ.get('AUTHENTICATION_KEY')
...
from urllib.request import urlopen
[...]
@main.route('/', methods=['GET', 'POST'])
def index():
    [...]
    if request.method == 'POST':
        url = request.form.get('url', '')
        [...]
        if not is_safe_url(url):
            logger.warning(f"[!] Unsafe URL detected: {url}")
            return render_template("result.html", domain=url, result="Blocked by blacklist.")
        # TODO: Extract information from the domain, and check if they are with us.
        try:
            preview = urlopen(url).read().decode('utf-8', errors='ignore')
            [...]
        except Exception as e:
            [...]
        [...]
...
from urllib.request import urlopen
[...]
@main.route('/', methods=['GET', 'POST'])
def index():
    [...]
    if request.method == 'POST':
        try:
            preview = urlopen(url).read().decode('utf-8', errors='ignore')
            [...]
            result = f"Website Responds with: {preview}"
        except Exception as e:
            [...]
        [...]
        return render_template("result.html", domain=url, result=result, scan=scan)
...
{% block cont

### recon: Service "Domain Scanner" (command 2)

If we search for that variable, we'll find that the Python Flask web application has that, and it's in src/src/customer_app/app/routes.py: However, this AUTHENTICATION_KEY is never used. In POST route /, it'll send a GET request to a URL using urlopen from urllib.request. The URL is from our POST parameter url: After that, it'll render the response body in template result.html: result.html: Therefore, the response body will be displayed/reflected in the template. But before it opens our given UR

```bash
# Start the RPC backend as the correct user
su - rpcservice -c "cd /home/rpcservice/rpc_service && /usr/local/bin/python3 server.py &"

# Start customer app
su - customerapp -c "cd /home/customerapp/customer_app && /usr/local/bin/python3 run.py"
```

**Expected:** import os
[...]
AUTHENTICATION_KEY = os.environ.get('AUTHENTICATION_KEY')
...
from urllib.request import urlopen
[...]
@main.route('/', methods=['GET', 'POST'])
def index():
    [...]
    if request.method == 'POST':
        url = request.form.get('url', '')
        [...]
        if not is_safe_url(url):
            logger.warning(f"[!] Unsafe URL detected: {url}")
            return render_template("result.html", domain=url, result="Blocked by blacklist.")
        # TODO: Extract information from the domain, and check if they are with us.
        try:
            preview = urlopen(url).read().decode('utf-8', errors='ignore')
            [...]
        except Exception as e:
            [...]
        [...]
...
from urllib.request import urlopen
[...]
@main.route('/', methods=['GET', 'POST'])
def index():
    [...]
    if request.method == 'POST':
        try:
            preview = urlopen(url).read().decode('utf-8', errors='ignore')
            [...]
            result = f"Website Responds with: {preview}"
        except Exception as e:
            [...]
        [...]
        return render_template("result.html", domain=url, result=result, scan=scan)
...
{% block cont

### recon: Service "Domain Scanner" (command 3)

If we search for that variable, we'll find that the Python Flask web application has that, and it's in src/src/customer_app/app/routes.py: However, this AUTHENTICATION_KEY is never used. In POST route /, it'll send a GET request to a URL using urlopen from urllib.request. The URL is from our POST parameter url: After that, it'll render the response body in template result.html: result.html: Therefore, the response body will be displayed/reflected in the template. But before it opens our given UR

Documented artifact:
POST /register HTTP/1.1
Host: dev.customer.ductf
Content-Type: application/x-www-form-urlencoded
Content-Length: 33

username=siunam&password=<REDACTED_SECRET>

**Expected:** import os
[...]
AUTHENTICATION_KEY = os.environ.get('AUTHENTICATION_KEY')
...
from urllib.request import urlopen
[...]
@main.route('/', methods=['GET', 'POST'])
def index():
    [...]
    if request.method == 'POST':
        url = request.form.get('url', '')
        [...]
        if not is_safe_url(url):
            logger.warning(f"[!] Unsafe URL detected: {url}")
            return render_template("result.html", domain=url, result="Blocked by blacklist.")
        # TODO: Extract information from the domain, and check if they are with us.
        try:
            preview = urlopen(url).read().decode('utf-8', errors='ignore')
            [...]
        except Exception as e:
            [...]
        [...]
...
from urllib.request import urlopen
[...]
@main.route('/', methods=['GET', 'POST'])
def index():
    [...]
    if request.method == 'POST':
        try:
            preview = urlopen(url).read().decode('utf-8', errors='ignore')
            [...]
            result = f"Website Responds with: {preview}"
        except Exception as e:
            [...]
        [...]
        return render_template("result.html", domain=url, result=result, scan=scan)
...
{% block cont

### exploitation: Bypassing `authorized_ips` allow list

Now we have one thing left in order to exploit the format string vulnerability: the authorized_ips list attribute in object config. Unintended: Just Add More X-Forwarded-For Headers When we send a request to host dev.rpc-service.ductf, it'll return 1 received IP: Despite we didn't provide any X-Forwarded-For header, the reverse proxy, Pound, rewrote our request and added the X-Forwarded-For header. By default, Pound adds the forwarded headers to the original request: X-Forwarded-For: header pass

Documented artifact:
GET /ping HTTP/1.1
Host: dev.rpc-service.ductf
Auth-Key: fake_token
X-Forwarded-For: 127.0.0.1

**Expected:** static int
add_forwarded_headers (POUND_HTTP *phttp)
{
  [...]
  stringbuf_printf (&sb, "X-Forwarded-For: %s",
            addr2str (caddr, sizeof (caddr), &phttp->from_host, 1));
  if ((str = stringbuf_finish (&sb)) == NULL
      || http_header_list_append (&phttp->request.headers, str, H_APPEND))
    {
      stringbuf_free (&sb);
      return -1;
    }
  [...]
...
HTTP/1.1 403 
Content-Length: 138
Content-Type: text/plain

Access denied: You are not allowed:to access this service. Only 127.0.0.1 are allowed access.. 
The IP recieved was: 127.0.0.1, {target_ip}
...
void
save_forwarded_header (POUND_HTTP *phttp)
{
  [...]
  hname = get_forwarded_header_name (phttp);
  if ((hdr = http_header_list_locate_name (&phttp->request.headers,
                       hname, strlen (hname))) != NULL)
    {
      if (is_combinable_header (hdr))
    {
      if ((val = http_header_get_value (hdr)) != NULL)
        phttp->orig_forwarded_header = xstrdup (val);
    }
  [...]
...
HTTP/1.1 403 
Content-Length: 124
Content-Type: text/plain

Access denied: You are not allowed:to access this service. Only 127.0.0.1 are allowed access.. 
The IP recieved was: {target_ip}
...
HTTP/1.1 200 
Content-Length: 5

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `DownUnderCTF-2025/web/sodium/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2025/web/sodium/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F553CF3F76F00F0F`
> Repository: hackthebox/business-ctf-2025
> Original path: web/QuickBlog/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/web/QuickBlog/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

QuickBlog 27th December 2024 / D24.xx.xx ​Prepared By: DrBrad ​Challenge Author(s): DrBrad ​Difficulty: Hard ​Classification: Official

## Concept

QuickBlog 27th December 2024 / D24.xx.xx ​Prepared By: DrBrad ​Challenge Author(s): DrBrad ​Difficulty: Hard ​Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Prerequisites

- RUN pip install --no-cache-dir -r requirements.txt COPY conf/supervisord.conf /etc/supervisord.conf COPY conf/readflag.c / RUN gcc -o /readflag /readflag.c && chmod 4755 /readflag && rm /readflag.c

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Understanding of Javascript
- Understanding of Python
- Understanding of HTTP

## Tools

python, strings, file

## Phases

### analysis: Back-End

Let's have a look at the source code to better understand the app. We will start with the Dockerfile. The actions that concern us are: Chromium is downloaded The http proxy envs are set The readflag program is compiled and placed to root directory Setting of these vars will force chromium instances to use http://127.0.0.1:9999 as a proxy, however since there is no such service running, any http traffic upstream of the container's network will be dropped. Now lets look at conf/supervisord.conf. W

Documented artifact:
FROM python:3.11-alpine

# Install dependencies
RUN apk add --update --no-cache gcc build-base musl-dev supervisor chromium chromium-chromedriver

# Add chromium to PATH
ENV PATH="/usr/lib/chromium:${PATH}"

# Copy flag
COPY flag.txt /flag.txt

# Upgrade pip
RUN python -m pip install --upgrade pip

# Setup app
RUN mkdir -p /app

# Add application
WORKDIR /app
COPY challenge .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Setup supervisord
COPY conf/supervisord.conf /etc/supervisord.conf

# Setup readflag program
COPY conf/readflag.c /
RUN gcc -o /readflag /readflag.c && chmod 4755 /readflag && rm /readflag.c

# Expose port
EXPOSE 1337

# Prevent outbound traffic
ENV http_proxy="http://127.0.0.1:9999"
ENV https_proxy="http://127.0.0.1:9999"
ENV HTTP_PROXY="http://127.0.0.1:9999"
ENV HTTPS_PROXY="http://127.0.0.1:9999"
ENV no_proxy="127.0.0.1,localhost"

# Create entrypoint and start supervisord
COPY --chown=root entrypoint.sh /entry

**Expected:** [supervisord]
user=root
nodaemon=true
logfile=/dev/null
logfile_maxbytes=0
pidfile=/run/supervisord.pid

[program:cherrypy]
command=python3 app.py
directory=/app
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0
...
class BlogAPI:
@cherrypy.expose
def index(self):
    username = cherrypy.session.get('username')
    if not username:
        raise cherrypy.HTTPRedirect('/login')
    
    posts_html = []
    for post in sorted(posts, key=lambda x: x['timestamp'], reverse=True):
        posts_html.append(f'''
            
                {post['title']}
                By {post['author']} on {post['timestamp']}
                
                    Loading...
                
            
        ''')

    admin_link = 'Admin Page' if is_admin(username) else ''

    return self.render_template(f'''
        
            Welcome, {us

### analysis: Back-End (command 2)

Let's have a look at the source code to better understand the app. We will start with the Dockerfile. The actions that concern us are: Chromium is downloaded The http proxy envs are set The readflag program is compiled and placed to root directory Setting of these vars will force chromium instances to use http://127.0.0.1:9999 as a proxy, however since there is no such service running, any http traffic upstream of the container's network will be dropped. Now lets look at conf/supervisord.conf. W

```bash
#!/bin/sh

# Random password function
function genPass() {
    echo -n $RANDOM | md5sum | head -c 32
}

# Set environment variables
export ADMIN_PASSWORD=$(genPass)

# Change flag name
mv /flag.txt /flag$(cat /dev/urandom | tr -cd "a-f0-9" | head -c 10).txt

# Secure entrypoint
chmod 600 /entrypoint.sh

# Launch supervisord
/usr/bin/supervisord -c /etc/supervisord.conf
```

**Expected:** [supervisord]
user=root
nodaemon=true
logfile=/dev/null
logfile_maxbytes=0
pidfile=/run/supervisord.pid

[program:cherrypy]
command=python3 app.py
directory=/app
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0
...
class BlogAPI:
@cherrypy.expose
def index(self):
    username = cherrypy.session.get('username')
    if not username:
        raise cherrypy.HTTPRedirect('/login')
    
    posts_html = []
    for post in sorted(posts, key=lambda x: x['timestamp'], reverse=True):
        posts_html.append(f'''
            
                {post['title']}
                By {post['author']} on {post['timestamp']}
                
                    Loading...
                
            
        ''')

    admin_link = 'Admin Page' if is_admin(username) else ''

    return self.render_template(f'''
        
            Welcome, {us

### analysis: Back-End (command 3)

Let's have a look at the source code to better understand the app. We will start with the Dockerfile. The actions that concern us are: Chromium is downloaded The http proxy envs are set The readflag program is compiled and placed to root directory Setting of these vars will force chromium instances to use http://127.0.0.1:9999 as a proxy, however since there is no such service running, any http traffic upstream of the container's network will be dropped. Now lets look at conf/supervisord.conf. W

```c
#include
#include

int main()
{
    setuid(0);
    system("cat /flag*");
}
```

**Expected:** [supervisord]
user=root
nodaemon=true
logfile=/dev/null
logfile_maxbytes=0
pidfile=/run/supervisord.pid

[program:cherrypy]
command=python3 app.py
directory=/app
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0
...
class BlogAPI:
@cherrypy.expose
def index(self):
    username = cherrypy.session.get('username')
    if not username:
        raise cherrypy.HTTPRedirect('/login')
    
    posts_html = []
    for post in sorted(posts, key=lambda x: x['timestamp'], reverse=True):
        posts_html.append(f'''
            
                {post['title']}
                By {post['author']} on {post['timestamp']}
                
                    Loading...
                
            
        ''')

    admin_link = 'Admin Page' if is_admin(username) else ''

    return self.render_template(f'''
        
            Welcome, {us

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `web/QuickBlog/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/web/QuickBlog/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

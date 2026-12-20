# Chatting Service

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E91E4F30F63AF905`
> Repository: siunam321/CTF-Writeups
> Original path: Codegate-CTF-2024-Preliminary/web/Chatting-Service/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Codegate-CTF-2024-Preliminary/web/Chatting-Service/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Codegate CTF 2024 Preliminary
**Difficulty:** 

## Description

Solved by: @siunam 82 solves / 250 points Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Concept

Solved by: @siunam 82 solves / 250 points Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Chatting Service and recover the flag.

## Prerequisites

- Install: sudo apt install libmemcached-tools

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Exploitation
- Exploitation (command 2)

## Tools

burpsuite, netcat, python, file, docker

## Phases

### enumeration: Enumeration

Index page: In here, we can see that we'll need to be authenticated in order to use the web application. Let's first click the "Signup" link to create a new account! Sign up page: Burp Suite HTTP history: When we clicked the "Register" button, it'll send a POST request to /signup with parameter username and password. After that, the web server respond to us with 2 new cookies, which are UserName and Session, as well as redirected us to the index page (/). Now, let's sign in to our newly created

```bash
# admin://whoami
cd /tmp &&whoami
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/Codegate-CTF-2024-Preliminary/web/Chatting-Service)-[2024.06.02|18:35:14(HKT)]
└> file for_user.zip                                                                            
ufor_user.zip: Zip archive data, at least v2.0 to extract, compression method=store
┌[siunam♥Mercury]-(~/ctf/Codegate-CTF-2024-Preliminary/web/Chatting-Service)-[2024.06.02|18:35:18(HKT)]
└> unzip for_user.zip 
Archive:  for_user.zip
   creating: Flask/
   creating: Go/
   creating: Memcache/
   creating: Mysql/
  inflating: docker-compose.yml      
   creating: Flask/env/
   creating: Flask/src/
  inflating: Flask/Dockerfile        
  inflating: Flask/entrypoint.sh     
  inflating: Flask/env/memcached.conf  
   creating: Flask/src/templates/
  inflating: Flask/src/requirements.txt  
  inflating: Flask/src/app.py        
  inflating: Flask/src/terminal      
  inflating: Flask/src/terminal.c    
  inflating: Flask/src/templates/main.html  
  inflating: Flask/src/templates/undefinedcolumn
...
[...]
if __name__ == '__main__':
    [...]
    app.run(host='0.0.0.0',debug=True,port=5000)
...
from pymemcache.client.base import Client
[...]
client = Client(memcache_ip)
[...]
try:

### enumeration: Enumeration (command 2)

Index page: In here, we can see that we'll need to be authenticated in order to use the web application. Let's first click the "Signup" link to create a new account! Sign up page: Burp Suite HTTP history: When we clicked the "Register" button, it'll send a POST request to /signup with parameter username and password. After that, the web server respond to us with 2 new cookies, which are UserName and Session, as well as redirected us to the index page (/). Now, let's sign in to our newly created

```python
filtered = ["memccat", "memcstat", "memcdump", "nc", "bash", "/bin", "/sh", "export", "env", "socket", "connect", "open", "set", "membash", "delete", "flush_all", "stats", "which" , "python", "perl", "rm", "mkdir", ".", "/"]
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/Codegate-CTF-2024-Preliminary/web/Chatting-Service)-[2024.06.02|18:35:14(HKT)]
└> file for_user.zip                                                                            
ufor_user.zip: Zip archive data, at least v2.0 to extract, compression method=store
┌[siunam♥Mercury]-(~/ctf/Codegate-CTF-2024-Preliminary/web/Chatting-Service)-[2024.06.02|18:35:18(HKT)]
└> unzip for_user.zip 
Archive:  for_user.zip
   creating: Flask/
   creating: Go/
   creating: Memcache/
   creating: Mysql/
  inflating: docker-compose.yml      
   creating: Flask/env/
   creating: Flask/src/
  inflating: Flask/Dockerfile        
  inflating: Flask/entrypoint.sh     
  inflating: Flask/env/memcached.conf  
   creating: Flask/src/templates/
  inflating: Flask/src/requirements.txt  
  inflating: Flask/src/app.py        
  inflating: Flask/src/terminal      
  inflating: Flask/src/terminal.c    
  inflating: Flask/src/templates/main.html  
  inflating: Flask/src/templates/undefinedcolumn
...
[...]
if __name__ == '__main__':
    [...]
    app.run(host='0.0.0.0',debug=True,port=5000)
...
from pymemcache.client.base import Client
[...]
client = Client(memcache_ip)
[...]
try:

### exploitation: Exploitation

Putting everything back together, we can get the flag via: 1. Register a new account at the Golang web application 2. Login and get the new session cookie's value at the Golang web application 3. Login to the exposed "internal" Flask web application with a command parameter that gets the flag Since we already done the first step, we can now first login to our new account and jot down the new session cookie's value: In my case, the new session cookie's value is 1798d735-438c-4513-8685-014f4df3f18

```bash
sudo apt install libmemcached-tools
memcstat --servers=127.0.0.1 #Get stats
memcdump --servers=127.0.0.1 #Get all items
memccat  --servers=127.0.0.1    #Get info inside the item(s)
```

**Expected:** output.

### exploitation: Exploitation (command 2)

Putting everything back together, we can get the flag via: 1. Register a new account at the Golang web application 2. Login and get the new session cookie's value at the Golang web application 3. Login to the exposed "internal" Flask web application with a command parameter that gets the flag Since we already done the first step, we can now first login to our new account and jot down the new session cookie's value: In my case, the new session cookie's value is 1798d735-438c-4513-8685-014f4df3f18

```bash
memccat --servers=127.0.0.1 flag
```

**Expected:** output.

### exploitation: Exploitation (command 3)

Putting everything back together, we can get the flag via: 1. Register a new account at the Golang web application 2. Login and get the new session cookie's value at the Golang web application 3. Login to the exposed "internal" Flask web application with a command parameter that gets the flag Since we already done the first step, we can now first login to our new account and jot down the new session cookie's value: In my case, the new session cookie's value is 1798d735-438c-4513-8685-014f4df3f18

```python
filtered = ["memccat", "memcstat", "memcdump", "nc", "bash", "/bin", "/sh", "export", "env", "socket", "connect", "open", "set", "membash", "delete", "flush_all", "stats", "which" , "python", "perl", "rm", "mkdir", ".", "/"]
```

**Expected:** output.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Codegate-CTF-2024-Preliminary/web/Chatting-Service/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Codegate-CTF-2024-Preliminary/web/Chatting-Service/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# The Mindful Zone

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EBCC6AB674F422C9`
> Repository: siunam321/CTF-Writeups
> Original path: pbctf-2023/Web/The-Mindful-Zone/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/pbctf-2023/Web/The-Mindful-Zone/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Pbctf 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★ 10 solves / 329 points

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★ 10 solves / 329 points

## Objective

Reproduce the documented solution for The Mindful Zone and recover the flag.

## Prerequisites

- Install: apt-get install -y --no-install-recommends zoneminder=1.36.32-bionic1 && \

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)

## Tools

curl, file, docker

## Phases

### enumeration: Enumeration

In this challenge, we can download a file: Let's read the Dockerfile first: As you can see, it's using MySQL as the DBMS (Database Management System), Apache as the web server, PHP as the server language. But most importantly, it also installed zoneminder version 1.36.32-bionic1. Moreover, there is a readflag executable to read the flag. That being said, our final goal should be gain Remote Code Execution (RCE), and get a shell on the challenge's machine. entrypoint.sh: In here, it runs a MySQL

```bash
┌[siunam♥earth]-(~/ctf/pbctf-2023/Web/The-Mindful-Zone)-[2023.02.18|22:05:40(HKT)]
└> file handout.zip
handout.zip: Zip archive data, at least v2.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/pbctf-2023/Web/The-Mindful-Zone)-[2023.02.18|22:05:41(HKT)]
└> unzip handout.zip
Archive:  handout.zip
   creating: the-mindful-zone/
  inflating: the-mindful-zone/Dockerfile
  inflating: the-mindful-zone/entrypoint.sh
 extracting: the-mindful-zone/flag.txt
  inflating: the-mindful-zone/readflag
  inflating: the-mindful-zone/readflag.c
```

**Expected:** ┌[siunam♥earth]-(~/ctf/pbctf-2023/Web/The-Mindful-Zone)-[2023.02.18|22:25:12(HKT)]
└> curl http://the-mindful-zone.chal.perfect.blue/zm/api/host/getVersion.json
{"success":false,"data":{"name":"Not Authenticated","message":"Not Authenticated","url":"\/zm\/api\/host\/getVersion.json","exception":{"class":"UnauthorizedException","code":401,"message":"Not Authenticated"}}}

### enumeration: Enumeration (command 2)

In this challenge, we can download a file: Let's read the Dockerfile first: As you can see, it's using MySQL as the DBMS (Database Management System), Apache as the web server, PHP as the server language. But most importantly, it also installed zoneminder version 1.36.32-bionic1. Moreover, there is a readflag executable to read the flag. That being said, our final goal should be gain Remote Code Execution (RCE), and get a shell on the challenge's machine. entrypoint.sh: In here, it runs a MySQL

```bash
┌[siunam♥earth]-(~/ctf/pbctf-2023/Web/The-Mindful-Zone/the-mindful-zone)-[2023.02.18|22:05:53(HKT)]
└> cat Dockerfile
FROM ubuntu:18.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && \
    apt-get -y --no-install-recommends install software-properties-common mysql-server apache2 php libapache2-mod-php php-mysql && \
    add-apt-repository ppa:iconnor/zoneminder-1.36 && \
    service mysql start && \
    apt-get install -y --no-install-recommends zoneminder=1.36.32-bionic1 && \
    apt-get clean

RUN sed -i 's/\[mysqld\]/[mysqld\]\nsql_mode = NO_ENGINE_SUBSTITUTION\n/' /etc/mysql/mysql.conf.d/mysqld.cnf

COPY flag.txt /flag.txt
COPY entrypoint.sh /entrypoint.sh
COPY readflag /readflag
RUN chmod 700 /flag.txt && chmod +sx /readflag

CMD bash -C '/entrypoint.sh';'bash'

# docker build -t mind .
# docker run --rm -it -p 8080:80 mind
# visit 127.0.0.1:8080/zm/
```

**Expected:** ┌[siunam♥earth]-(~/ctf/pbctf-2023/Web/The-Mindful-Zone)-[2023.02.18|22:25:12(HKT)]
└> curl http://the-mindful-zone.chal.perfect.blue/zm/api/host/getVersion.json
{"success":false,"data":{"name":"Not Authenticated","message":"Not Authenticated","url":"\/zm\/api\/host\/getVersion.json","exception":{"class":"UnauthorizedException","code":401,"message":"Not Authenticated"}}}

### enumeration: Enumeration (command 3)

In this challenge, we can download a file: Let's read the Dockerfile first: As you can see, it's using MySQL as the DBMS (Database Management System), Apache as the web server, PHP as the server language. But most importantly, it also installed zoneminder version 1.36.32-bionic1. Moreover, there is a readflag executable to read the flag. That being said, our final goal should be gain Remote Code Execution (RCE), and get a shell on the challenge's machine. entrypoint.sh: In here, it runs a MySQL

```bash
┌[siunam♥earth]-(~/ctf/pbctf-2023/Web/The-Mindful-Zone/the-mindful-zone)-[2023.02.18|22:05:54(HKT)]
└> cat entrypoint.sh
#!/bin/bash

service mysql start
service apache2 start

# admin pw = U6jJxLzEreSV1CjShdM4, different on real server
mysql -e "UPDATE zm.Config SET Value = '8kjQJQg7GB4vfu8yFE7WjzWfhHYMXYC3' WHERE Config.Name = 'ZM_AUTH_HASH_SECRET';"
mysql -e "UPDATE zm.Config SET Value = '1' WHERE Config.Name = 'ZM_OPT_USE_AUTH';"
mysql -e "UPDATE zm.Users SET Password = <REDACTED_SECRET>' WHERE Users.Username = 'admin';"

chmod 740 /etc/zm/zm.conf
chown root:www-data /etc/zm/zm.conf
chown -R www-data:www-data /usr/share/zoneminder/

a2enmod cgi
a2enmod rewrite
a2enconf zoneminder

service apache2 reload
service zoneminder start
```

**Expected:** ┌[siunam♥earth]-(~/ctf/pbctf-2023/Web/The-Mindful-Zone)-[2023.02.18|22:25:12(HKT)]
└> curl http://the-mindful-zone.chal.perfect.blue/zm/api/host/getVersion.json
{"success":false,"data":{"name":"Not Authenticated","message":"Not Authenticated","url":"\/zm\/api\/host\/getVersion.json","exception":{"class":"UnauthorizedException","code":401,"message":"Not Authenticated"}}}

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `pbctf-2023/Web/The-Mindful-Zone/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/pbctf-2023/Web/The-Mindful-Zone/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

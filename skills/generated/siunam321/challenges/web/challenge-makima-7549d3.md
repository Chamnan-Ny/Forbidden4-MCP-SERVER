---
id: challenge-makima-7549d3
name: Makima
description: Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★ 15 solves / 285 points
category: web
triggers: [makima, file_upload, pbctf 2023]
tools: [file, docker]
artifacts: [.yml, .zip, .png, .txt, .conf, .log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-203b9600961e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Makima

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-203b9600961e.json` (`TECH-C546C1E56AEC9D51`)
**Source validation:** `imported`

## When to use

- Makima
- file_upload
- Pbctf 2023

## Steps

### 1. Enumeration

In this challenge, we can download a file: Right of the bat, we see cdn, php, uploads. Does that mean this challenge is about CDN (Content Delivery Network) and file upload in PHP? docker-compose.yml: So this challenge has 2 services, web and cdn. web/Dockerfile: The flag is in /flag. web/php/index.php: Let's break it down! If POST parameter url is set: Append our supplied url to http://localhost:8080/cdn/ ($cdn_url) Get $cdn_url's uploaded file content $img, and suppress error messages (@) Read

```bash
┌[siunam♥earth]-(~/ctf/pbctf-2023/Web/Makima)-[2023.02.19|09:30:35(HKT)]
└> file dist.zip
dist.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/pbctf-2023/Web/Makima)-[2023.02.19|09:30:38(HKT)]
└> unzip dist.zip
Archive:  dist.zip
   creating: chall/
  inflating: chall/docker-compose.yml
   creating: chall/cdn/
  inflating: chall/cdn/app.py
  inflating: chall/cdn/Dockerfile
   creating: chall/web/
   creating: chall/web/php/
   creating: chall/web/php/uploads/
  inflating: chall/web/php/uploads/makima.png
  inflating: chall/web/php/index.php
 extracting: chall/web/flag.txt
   creating: chall/web/nginx/
  inflating: chall/web/nginx/www.conf
  inflating: chall/web/nginx/default.conf
  inflating: chall/web/Dockerfile
```

**Expected:** <?php function makeimg($data, $imgPath, $mime) { $img = imagecreatefromstring($data); switch($mime){ case 'image/png': $with_ext = $imgPath . '.png'; imagepng($img, $with_ext); break; case 'image/jpeg': $with_ext = $imgPath . '.jpg'; imagejpeg($img, $with_ext); break; case 'image/webp': $with_ext = $imgPath . '.webp'; imagewebp($img, $with_ext); break; case 'image/gif': $with_ext = $imgPath . '.gif'; imagegif($img, $with_ext); break; default: $with_ext = 0; break; } return $with_ext; } if(isset(

### 2. Enumeration (command 2)

In this challenge, we can download a file: Right of the bat, we see cdn, php, uploads. Does that mean this challenge is about CDN (Content Delivery Network) and file upload in PHP? docker-compose.yml: So this challenge has 2 services, web and cdn. web/Dockerfile: The flag is in /flag. web/php/index.php: Let's break it down! If POST parameter url is set: Append our supplied url to http://localhost:8080/cdn/ ($cdn_url) Get $cdn_url's uploaded file content $img, and suppress error messages (@) Read

```bash
┌[siunam♥earth]-(~/ctf/pbctf-2023/Web/Makima/chall)-[2023.02.19|09:38:29(HKT)]
└> cat docker-compose.yml
version: '3.7'

services:
  web:
    build: ./web/
    ports:
        - "127.0.0.1:80:8080"

  cdn:
    build: ./cdn/
```

**Expected:** <?php function makeimg($data, $imgPath, $mime) { $img = imagecreatefromstring($data); switch($mime){ case 'image/png': $with_ext = $imgPath . '.png'; imagepng($img, $with_ext); break; case 'image/jpeg': $with_ext = $imgPath . '.jpg'; imagejpeg($img, $with_ext); break; case 'image/webp': $with_ext = $imgPath . '.webp'; imagewebp($img, $with_ext); break; case 'image/gif': $with_ext = $imgPath . '.gif'; imagegif($img, $with_ext); break; default: $with_ext = 0; break; } return $with_ext; } if(isset(

### 3. Enumeration (command 3)

In this challenge, we can download a file: Right of the bat, we see cdn, php, uploads. Does that mean this challenge is about CDN (Content Delivery Network) and file upload in PHP? docker-compose.yml: So this challenge has 2 services, web and cdn. web/Dockerfile: The flag is in /flag. web/php/index.php: Let's break it down! If POST parameter url is set: Append our supplied url to http://localhost:8080/cdn/ ($cdn_url) Get $cdn_url's uploaded file content $img, and suppress error messages (@) Read

```bash
┌[siunam♥earth]-(~/ctf/pbctf-2023/Web/Makima/chall/web)-[2023.02.19|09:39:48(HKT)]
└> cat Dockerfile
FROM debian:bullseye

RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y \
        nginx \
        php7.4-fpm \
        php7.4-gd \
    && rm -rf /var/lib/apt/lists/

# nginx + fastcgi
RUN rm -rf /var/www/html/*
COPY nginx/default.conf /etc/nginx/sites-enabled/default
COPY nginx/www.conf /etc/php/7.4/fpm/pool.d/www.conf

RUN ln -sf /dev/stdout /var/log/nginx/access.log && \
    ln -sf /dev/stderr /var/log/nginx/error.log

# php
RUN mkdir -p /var/www/html/uploads && \
    chmod 703 /var/www/html/uploads

COPY php/uploads/makima.png /var/www/html/uploads/makima.png
COPY php/index.php /var/www/html/index.php

COPY flag.txt /flag

USER root
EXPOSE 8080

CMD /etc/init.d/php7.4-fpm start && \
    nginx -g 'daemon off;'
```

**Expected:** <?php function makeimg($data, $imgPath, $mime) { $img = imagecreatefromstring($data); switch($mime){ case 'image/png': $with_ext = $imgPath . '.png'; imagepng($img, $with_ext); break; case 'image/jpeg': $with_ext = $imgPath . '.jpg'; imagejpeg($img, $with_ext); break; case 'image/webp': $with_ext = $imgPath . '.webp'; imagewebp($img, $with_ext); break; case 'image/gif': $with_ext = $imgPath . '.gif'; imagegif($img, $with_ext); break; default: $with_ext = 0; break; } return $with_ext; } if(isset(

## Placeholders to review

`HKT`, `FROM`, `RUN`, `DEBIAN_FRONTEND`, `COPY`, `EXPOSE`, `CMD`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

# Bigspin

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D05149A87ECCC5D5`
> Repository: perfectblue/ctf-writeups
> Original path: 2019/midnightsun-ctf-2019-quals/bigspin/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/midnightsun-ctf-2019-quals/bigspin/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** 2019
**Difficulty:** 

## Description

Public 2019 write-up for Bigspin.

## Concept

Reproduce the documented solution for Bigspin and recover the flag.

## Objective

Reproduce the documented solution for Bigspin and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

wget, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** What's it gonna be? Are you an uberadmin, an admin, a user, or (most likely) just a pleb?

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Index of /user/

../
nginx.cÃ¶nf                                        05-Apr-2019 11:51                1253

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
server {
        listen 80;

        location / {
            root /var/www/html/public;
            try_files $uri $uri/index.html $uri/ =404;
        }

        location /user {
            allow 127.0.0.1;
            deny all;
            autoindex on;
            root /var/www/html/;
        }

        location /admin {
            internal;
            autoindex on;
            alias /var/www/html/admin/;
        }

        location /uberadmin {
            allow {target_ip};
            deny all;
            autoindex on;
            alias /var/www/html/uberadmin/;
        }

        location ~ /pleb([/a-zA-Z0-9.:%]+) {
            proxy_pass   http://example.com$1;
        }

        access_log /dev/stdout;
        error_log /dev/stdout;
    }

}

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
location /admin {
            internal;
            autoindex on;
            alias /var/www/html/admin/;
        }

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2019/midnightsun-ctf-2019-quals/bigspin/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/midnightsun-ctf-2019-quals/bigspin/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

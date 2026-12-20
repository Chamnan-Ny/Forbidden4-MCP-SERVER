# Photo Gallery - FLAG0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EBED05DD89AC87F9`
> Repository: testert1ng/hacker101-ctf
> Original path: photo_gallery/flag0/README.md
> Source: https://github.com/testert1ng/hacker101-ctf/blob/dabdea75ac6d72ae5796e5809f4a9330ff9ec301/photo_gallery/flag0/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hacker 101 CTF
**Difficulty:** 

## Description

Based on [FLAG1][1], when fetching an image id, it will return an image from the files directory. http://127.0.0.1/xxxxxxxxxx/fetch?id=1

## Concept

Based on [FLAG1][1], when fetching an image id, it will return an image from the files directory. http://127.0.0.1/xxxxxxxxxx/fetch?id=1

## Objective

Reproduce the documented solution for Photo Gallery - FLAG0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x01 Arbitrary File Read
- 0x01 Arbitrary File Read (command 2)
- 0x02 [uwsgi-nginx-flask-docker][3]
- 0x02 [uwsgi-nginx-flask-docker][3] (command 2)

## Tools

file, docker

## Phases

### analysis: 0x01 Arbitrary File Read

Normally id is integer, so decimal may make an error here. So when do UNION SELECT with the image name, it loads the image 1 again.

Documented artifact:
fetch?id=1.1

### analysis: 0x01 Arbitrary File Read (command 2)

Normally id is integer, so decimal may make an error here. So when do UNION SELECT with the image name, it loads the image 1 again.

Documented artifact:
id=1.1 UNION SELECT 'files/adorable.jpg' --

### analysis: 0x02 [uwsgi-nginx-flask-docker][3]

The [hint][4] shows the application run on [uwsgi-nginx-flask-docker][3]. So the configuration file is uwsgi.ini The file shows And the main file Can check the [main.py][2] [1]: ../flag1 [2]: ./main.py [3]: https://github.com/tiangolo/uwsgi-nginx-flask-docker [4]: ../

Documented artifact:
id=1.1 UNION SELECT 'uwsgi.ini' --

**Expected:** [uwsgi] module = main callable = app

### analysis: 0x02 [uwsgi-nginx-flask-docker][3] (command 2)

The [hint][4] shows the application run on [uwsgi-nginx-flask-docker][3]. So the configuration file is uwsgi.ini The file shows And the main file Can check the [main.py][2] [1]: ../flag1 [2]: ./main.py [3]: https://github.com/tiangolo/uwsgi-nginx-flask-docker [4]: ../

Documented artifact:
id=1.1 UNION SELECT 'main.py' --

**Expected:** [uwsgi] module = main callable = app

## Source

- Repository: `testert1ng/hacker101-ctf`
- Path: `photo_gallery/flag0/README.md`
- Commit: `dabdea75ac6d72ae5796e5809f4a9330ff9ec301`
- URL: https://github.com/testert1ng/hacker101-ctf/blob/dabdea75ac6d72ae5796e5809f4a9330ff9ec301/photo_gallery/flag0/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

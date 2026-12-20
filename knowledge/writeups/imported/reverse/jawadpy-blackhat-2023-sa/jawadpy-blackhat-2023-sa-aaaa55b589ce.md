# 2O77

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-885D56D3AD1EF3FD`
> Repository: JawadPy/BlackHat-2023-SA
> Original path: 2O77/solution/2O77.pdf
> Source: https://github.com/JawadPy/BlackHat-2023-SA/blob/5555f4170e05d085347087ee860a26273d07e08b/2O77/solution/2O77.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** BlackHat 2023 SA
**Difficulty:** 

## Description

Now save it. This text means when we are trying to access example.com it will redirect our browser or app to the localhost 127.0.0.1. We benefit from this if we are only hosting a website on 127.0.0.1. So now I’ll host a website on my localhost to see what updauer.exe is doing with example.com . Using this code saved as exploit.py : Now I run the server and the updauer.exe to see what's going on, and here what happens: Here I found that updauer.exe is trying to access this route: /api/v1/get/updates/IND032DNMI32DWNKJI923NHF43UBG39QOBF0N This is where the application is getting the updates from. I will edit my exploit.py to that route, it will be as below: Now I run updater.exe to fetch more

## Concept

Now save it. This text means when we are trying to access example.com it will redirect our browser or app to the localhost 127.0.0.1. We benefit from this if we are only hosting a website on 127.0.0.1. So now I’ll host a website on my localhost to see what updauer.exe is doing with example.com . Using this code saved as exploit.py : Now I run the server and the updauer.exe to see what's going on, and here what happens: Here I found that updauer.exe is trying to access this route: /api/v1/get/updates/IND032DNMI32DWNKJI923NHF43UBG39QOBF0N This is where the application is getting the updates from. I will edit my exploit.py to that route, it will be as below: Now I run updater.exe to fetch more

## Objective

Reproduce the documented solution for 2O77 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 127.0.0.1 example.com
- 127.0.0.1 example.com (command 2)
- 127.0.0.1 example.com (command 3)

## Tools

python, file

## Phases

### analysis: 127.0.0.1 example.com

Now save it. This text means when we are trying to access example.com it will redirect our browser or app to the localhost 127.0.0.1. We benefit from this if we are only hosting a website on 127.0.0.1. So now I’ll host a website on my localhost to see what updauer.exe is doing with example.com . Using this code saved as exploit.py : Now I run the server and the updauer.exe to see what's going on, and here what happens: Here I found that updauer.exe is trying to access this route: /api/v1/get/upd

```python
from
flask
import
Flask
```

**Expected:** app
.run(
'127.0.0.1'
,
80
,
debug
=
True
)
...
app
= Flask(
__name__
)
...
app
.run(
'127.0.0.1'
,
80
,
debug
=
True
)
...
index()
...
app
= Flask(
__name__
)
...
app
.run(
'127.0.0.1'
,
80
,
debug
=
True
)
...
app
.run(
'127.0.0.1'
,
80
,
debug
=
True
)

### analysis: 127.0.0.1 example.com (command 2)

Now save it. This text means when we are trying to access example.com it will redirect our browser or app to the localhost 127.0.0.1. We benefit from this if we are only hosting a website on 127.0.0.1. So now I’ll host a website on my localhost to see what updauer.exe is doing with example.com . Using this code saved as exploit.py : Now I run the server and the updauer.exe to see what's going on, and here what happens: Here I found that updauer.exe is trying to access this route: /api/v1/get/upd

```python
app
= Flask(
__name__
)
@
app
.route
(
'/'
)
def
index
():
return
''
```

**Expected:** app
.run(
'127.0.0.1'
,
80
,
debug
=
True
)
...
app
= Flask(
__name__
)
...
app
.run(
'127.0.0.1'
,
80
,
debug
=
True
)
...
index()
...
app
= Flask(
__name__
)
...
app
.run(
'127.0.0.1'
,
80
,
debug
=
True
)
...
app
.run(
'127.0.0.1'
,
80
,
debug
=
True
)

### analysis: 127.0.0.1 example.com (command 3)

Now save it. This text means when we are trying to access example.com it will redirect our browser or app to the localhost 127.0.0.1. We benefit from this if we are only hosting a website on 127.0.0.1. So now I’ll host a website on my localhost to see what updauer.exe is doing with example.com . Using this code saved as exploit.py : Now I run the server and the updauer.exe to see what's going on, and here what happens: Here I found that updauer.exe is trying to access this route: /api/v1/get/upd

```python
from
flask
import
Flask
```

**Expected:** app
.run(
'127.0.0.1'
,
80
,
debug
=
True
)
...
app
= Flask(
__name__
)
...
app
.run(
'127.0.0.1'
,
80
,
debug
=
True
)
...
index()
...
app
= Flask(
__name__
)
...
app
.run(
'127.0.0.1'
,
80
,
debug
=
True
)
...
app
.run(
'127.0.0.1'
,
80
,
debug
=
True
)

## Source

- Repository: `JawadPy/BlackHat-2023-SA`
- Path: `2O77/solution/2O77.pdf`
- Commit: `5555f4170e05d085347087ee860a26273d07e08b`
- URL: https://github.com/JawadPy/BlackHat-2023-SA/blob/5555f4170e05d085347087ee860a26273d07e08b/2O77/solution/2O77.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

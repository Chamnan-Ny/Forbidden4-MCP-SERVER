# Login System

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B30A1E8171CC9EEC`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2023/Login System/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/Login%20System/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** HITCON CTF 2023
**Difficulty:** 

## Description

A simple website where you can register, login and view your profile.

## Concept

A simple website where you can register, login and view your profile.

## Objective

Reproduce the documented solution for Login System and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- std/asynchttpserver` Request Smuggling
- std/asynchttpserver` Request Smuggling (command 2)
- std/json`'s behavior on large numbers
- Appendix: Instancer Fix

## Tools

python, file, docker

## Phases

### analysis: `std/asynchttpserver` Request Smuggling

In Nim's HTTP handling, it will try to check Transfer-Encoding is equal to chunked or not here, but it doesn't consider the case that chunked could be uppercased like CHUNKED. But in Node.js, Transfer-Encoding: CHUNKED is okay, and Node.js will handle it correctly, so this is a TE.TE request smuggling. So how to smuggle a request that Nim will accept? Nim's HTTP handling starts here, and the most important part is: And in the processRequest function, it will simply return true if request line do

Documented artifact:
while not client.isClosed:
    let retry = await processRequest(
        server, request, client, address, lineFut, callback
    )
    if not retry:
        client.close()
        break

**Expected:** return true if request line doesn't look like a HTTP request.

### analysis: `std/asynchttpserver` Request Smuggling (command 2)

In Nim's HTTP handling, it will try to check Transfer-Encoding is equal to chunked or not here, but it doesn't consider the case that chunked could be uppercased like CHUNKED. But in Node.js, Transfer-Encoding: CHUNKED is okay, and Node.js will handle it correctly, so this is a TE.TE request smuggling. So how to smuggle a request that Nim will accept? Nim's HTTP handling starts here, and the most important part is: And in the processRequest function, it will simply return true if request line do

```python
while True:
    line = readline(request)
    if not lookslikehttprequest(line):
        continue
    process(request)
```

**Expected:** return true if request line doesn't look like a HTTP request.

### analysis: `std/json`'s behavior on large numbers

The weird behavior can be demonstrated by this code: The output is: Apparently, the large number 22222222222222222222222 is parsed as a string, and when you modify it, it result in a malformed JSON somehow. This happens because std/json will try to parse a number as RawNumber if it can't be represented as integer sizes supported by Nim. And the RawNumber is actually a string with isUnquoted: true. The direct consequence is that the string won't be quoted when it is converted back to JSON.

```nim
import std/json

let jsonNode = parseJson("""{"a": 123, "b": "hello", "c": 22222222222222222222222}""")

for key in keys(jsonNode):
    if jsonNode[key].kind == JString:
        echo key, " ", jsonNode[key].str
        jsonNode[key].str = "abcd"
echo $jsonNode
```

**Expected:** b hello
c 22222222222222222222222
{"a":123,"b":"abcd","c":abcd}

### analysis: Appendix: Instancer Fix

This is not related to solving the challenge, but there is a mistake in ./spawner/Dockerfile that needs to be fixed for running the instancer. That said, if all you need is to run the challenge locally, just cd web; docker-compose up -d and you are good to go.

Documented artifact:
--- spawner/Dockerfile  2023-09-09 23:55:37.376919309 +0800
+++ spawner/Dockerfile.new      2023-09-09 23:55:52.976914563 +0800
@@ -5,8 +5,8 @@
 COPY ./image /image
 RUN mkdir /www
 COPY ./www/package.json ./www/yarn.lock /www
+WORKDIR /www
 RUN yarn
 COPY ./www /www
-WORKDIR /www

 ENTRYPOINT ["/www/run.sh"]

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2023/Login System/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/Login%20System/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

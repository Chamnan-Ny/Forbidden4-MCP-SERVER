# self-ssrf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0B6D029FCFF097E7`
> Repository: justcatthefish/ctf-writeups
> Original path: 2024-11-23-Seccon-Quals13/web_self-ssrf/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/web_self-ssrf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** 2024 11 23 Seccon Quals 13
**Difficulty:** 

## Description

The target app serves two endpoints and has a middleware. The middleware returns a static response unless you send a request with the flag parameter in the query. The /flag endpoint returns the flag if the flag parameter is equal to the actual flag. It is a strict comparison without type casting. The /ssrf endpoint takes the req.url, changes the path to /flag, appends a real flag, makes a fetch to that location and returns the response. So without the middleware, we would make the request to /ssrf, it would append a real flag and make a request to /flag?flag=<REDACTED_FLAG> and that would return us the flag. But because the midleware forces us to send a flag parameter of our own, no matter if we send: flag=a flag= flag[1]=a flag[key]=value the second request will have two flags - our one and the real one. It will be converted to either an array or an object which will never pass the ===

## Concept

The target app serves two endpoints and has a middleware. The middleware returns a static response unless you send a request with the flag parameter in the query. The /flag endpoint returns the flag if the flag parameter is equal to the actual flag. It is a strict comparison without type casting. The /ssrf endpoint takes the req.url, changes the path to /flag, appends a real flag, makes a fetch to that location and returns the response. So without the middleware, we would make the request to /ssrf, it would append a real flag and make a request to /flag?flag=<REDACTED_FLAG> and that would return us the flag. But because the midleware forces us to send a flag parameter of our own, no matter if we send: flag=a flag= flag[1]=a flag[key]=value the second request will have two flags - our one and the real one. It will be converted to either an array or an object which will never pass the ===

## Objective

Reproduce the documented solution for self-ssrf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The solution
- The solution (command 2)

## Tools

strings

## Phases

### exploitation: The solution

The solution was to send /ssrf?flag[a=]=b. When parsed by the middleware, the a= would be treated as the object key and the second equal sign as the value separator. The req.query object would be While this behaviour of allowing to send objects or arrays in a URL query is pretty common in web frameworks, it isn't part of the standard. Technically, a query contains key=value pairs of strings, separated by an equal sign. That's why new URL('/ssrf?flag%5Ba=%5D=b') treats the first equal sign as the

Documented artifact:
{
  "flag": {
    "a=": "b"
  }
}

### exploitation: The solution (command 2)

The solution was to send /ssrf?flag[a=]=b. When parsed by the middleware, the a= would be treated as the object key and the second equal sign as the value separator. The req.query object would be While this behaviour of allowing to send objects or arrays in a URL query is pretty common in web frameworks, it isn't part of the standard. Technically, a query contains key=value pairs of strings, separated by an equal sign. That's why new URL('/ssrf?flag%5Ba=%5D=b') treats the first equal sign as the

Documented artifact:
{
  "flag[a": "]=b",
  "flag": "<REDACTED_FLAG>"
}

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2024-11-23-Seccon-Quals13/web_self-ssrf/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/web_self-ssrf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

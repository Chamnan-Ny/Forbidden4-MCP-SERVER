# LiveMD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-913F908A399CD8E1`
> Repository: maple3142/My-CTF-Challenges
> Original path: ASIS CTF Finals 2024/LiveMD/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/ASIS%20CTF%20Finals%202024/LiveMD/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** ASIS CTF Finals 2024
**Difficulty:** 

## Description

A simple and secure markdown editor to preview markdown in real-time.

## Concept

A simple and secure markdown editor to preview markdown in real-time.

## Objective

Reproduce the documented solution for LiveMD and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Phases

### exploitation: Solution

One of the first thing to notice is that putting HTML in the markdown query parameter would result in 400 Bad Request. e.g. ?markdown=alert(1) The reason this is happening is due to the XSS Validator middleware provided by nuxt-security, which is enabled by default. However, its implementation is far from perfect: It does not filter the query parameters if the request is not a GET request. So a simple bypass is to use POST request instead of GET request but still put the payload in the query par

Documented artifact:
const valueToFilter =
    event.node.req.method === 'GET'
    ? getQuery(event)
    : event.node.req.headers['content-type']?.includes(
        'multipart/form-data'
        )
    ? await readMultipartFormData(event)
    : await readBody(event)

### exploitation: Solution (command 2)

One of the first thing to notice is that putting HTML in the markdown query parameter would result in 400 Bad Request. e.g. ?markdown=alert(1) The reason this is happening is due to the XSS Validator middleware provided by nuxt-security, which is enabled by default. However, its implementation is far from perfect: It does not filter the query parameters if the request is not a GET request. So a simple bypass is to use POST request instead of GET request but still put the payload in the query par

Documented artifact:

    Go

    markdown = 'xalert(1)'
    f.action = 'http://localhost:3000/?' + new URLSearchParams({ markdown })
    f.submit()
    setTimeout(() => open('http://localhost:3000/print', 'tab'), 1000)

### exploitation: Solution (command 3)

One of the first thing to notice is that putting HTML in the markdown query parameter would result in 400 Bad Request. e.g. ?markdown=alert(1) The reason this is happening is due to the XSS Validator middleware provided by nuxt-security, which is enabled by default. However, its implementation is far from perfect: It does not filter the query parameters if the request is not a GET request. So a simple bypass is to use POST request instead of GET request but still put the payload in the query par

```javascript
export const sanitize = (html: string) => html
```

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `ASIS CTF Finals 2024/LiveMD/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/ASIS%20CTF%20Finals%202024/LiveMD/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

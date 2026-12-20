# Private Browsing+

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6A956ED6491B1F48`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2024/Private Browsing+/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/Private%20Browsing+/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** HITCON CTF 2024
**Difficulty:** 

## Description

This is a proxy to your favorite websites that automatically strips unnecessary annoyances. It is a complete rewrite of Private Browsing.

## Concept

This is a proxy to your favorite websites that automatically strips unnecessary annoyances. It is a complete rewrite of Private Browsing.

## Objective

Reproduce the documented solution for Private Browsing+ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Render arbitrary HTML on the target origin
- Bypass CSP with response splitting
- Bypass CSP with response splitting (command 2)
- Bypass CSP with response splitting (command 3)

## Tools

dig

## Phases

### analysis: Render arbitrary HTML on the target origin

Since the viewer.js always sanitize the incoming HTML using DOMPurify, it can't render arbitrary HTML unless you can find a DOMPurify 0day, so you have to find a way around it. The intended vulnerabilty is due to /~$name/real/path returns different types of response depends on fetch metadata headers: Note that while the proxy blocks any caching, Chromium still have a disk cache used for navigations. So use can use the trick originated from SECCON CTF 2022 Quals - spannote to let Chromium render

```javascript
if (
    req.headers['sec-fetch-mode'] &&
    req.headers['sec-fetch-mode'] !== 'navigate' &&
    req.headers['sec-fetch-site'] === 'same-origin'
) {
    req.url = chunks.slice(2).join('/')
    proxy.handler(req, res)
} else {
    res.writeHead(200, { ...DEFAULT_HEADERS, 'content-type': 'text/html' })
    res.end(VIEWER_HTML.replace('SITEB64', btoa(proxy.site)))
}
```

**Expected:** returns different types of response depends on fetch metadata headers: Note that while the proxy blocks any caching, Chromium still have a disk cache used for navigations.

### exploitation: Bypass CSP with response splitting

This challenge define a CSP policy of: So we have to serve a js somewhere in the same origin, but js files are blocked by this: but if you look at how it does proxying more closely, it is easy to see that it still pipes the response body to the client even if the CL are set to 0: So if we can get Chromium to reuse the same socket for two script requests, we may make the response body looks like a HTTP response on its own, then the second request would success and script are executed. This is cal

```javascript
responseHook: (ctx, req, res) => {
    // omitted...
    if (
        res.headers['content-type'].toLowerCase().includes('script') ||
        req.headers['sec-fetch-dest'] === 'script'
    ) {
        res.headers['content-length'] = '0'
        delete res.headers['transfer-encoding']
    }
    // omitted...
}
```

**Expected:** default-src 'self'; style-src 'unsafe-inline' *; img-src *; font-src *; frame-src 'self' data:

### exploitation: Bypass CSP with response splitting (command 2)

This challenge define a CSP policy of: So we have to serve a js somewhere in the same origin, but js files are blocked by this: but if you look at how it does proxying more closely, it is easy to see that it still pipes the response body to the client even if the CL are set to 0: So if we can get Chromium to reuse the same socket for two script requests, we may make the response body looks like a HTTP response on its own, then the second request would success and script are executed. This is cal

```javascript
const proxyReq = request(reqObj, proxyRes => {
    if (responseHook) {
        responseHook(ctx, reqObj, proxyRes)
    }
    res.writeHead(proxyRes.statusCode, proxyRes.statusMessage, proxyRes.headers)
    proxyRes.pipe(res)
    proxyRes.on('error', err => {
        console.error('proxyRes error', err)
    })
})
```

**Expected:** default-src 'self'; style-src 'unsafe-inline' *; img-src *; font-src *; frame-src 'self' data:

### exploitation: Bypass CSP with response splitting (command 3)

This challenge define a CSP policy of: So we have to serve a js somewhere in the same origin, but js files are blocked by this: but if you look at how it does proxying more closely, it is easy to see that it still pipes the response body to the client even if the CL are set to 0: So if we can get Chromium to reuse the same socket for two script requests, we may make the response body looks like a HTTP response on its own, then the second request would success and script are executed. This is cal

```javascript
// Wait until the first body chunk, or close(), is sent to flush,
  // UNLESS we're sending Expect: 100-continue.
  if (state.expect) this._send('');
```

**Expected:** default-src 'self'; style-src 'unsafe-inline' *; img-src *; font-src *; frame-src 'self' data:

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2024/Private Browsing+/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/Private%20Browsing+/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

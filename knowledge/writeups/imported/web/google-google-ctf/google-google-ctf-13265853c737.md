# Postviewer v2 - writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9AC072D76C9F447C`
> Repository: google/google-ctf
> Original path: 2023/quals/web-postviewer2/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/web-postviewer2/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** 2023
**Difficulty:** 

## Description

I fixed all the bugs from the last year challenge so it should be secure now. Ri1ght? Attachment https://postviewer2-web.2023.ctfcompetition.com From the UI side, the challenge looked exactly like the previous year's Postviewer. The core change is that: 1. There is no querySelector injection anymore but rather the file gets rendered via document.getElementById 2. The file is transferred to a new shim via iframe.contentWindow?.postMessage({ body, mimeType, sandbox}, url.origin), where: 1. sandbox is set to ['allow-scripts'] 2. url.origin is a random origin generated on the client-side 3. A new shim page, that is used to render the file, is hosted on sbx-.postviewer2-web.2023.ctfcompetition.com/shim.html origin with Content-Security-Policy set to frame-src: blob: 4. The main page has Content-Security-Policy set to frame-ancestors *.postviewer2-web.2023.ctfcompetition.com; frame-src *.postv

## Concept

Even though the exploit is rather complex, the challenge had only one vulnerability! The vulnerability lies in shim.html. Players could notice that allow-same-origin is strictly forbidden but the check can be easily bypassed. It's not widely known, but a regular expression with a global flag cannot be used indefinitely. It's due to the behavior that after a first successful match, the lastIndex will increase and consecutive searches will yield no matches. To bypass the check, players could simply send sandbox: ['allow-same-origin', 'allow-same-origin', 'allow-scripts'] and hence achieve XSS on any sbx-*.postviewer2-web.2023.ctfcompetition.com. However, the flag is rendered on a random origin

## Objective

Reproduce the documented solution for Postviewer v2 - writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- One vulnerability

## Tools

file

## Phases

### analysis: One vulnerability

Even though the exploit is rather complex, the challenge had only one vulnerability! The vulnerability lies in shim.html. Players could notice that allow-same-origin is strictly forbidden but the check can be easily bypassed. It's not widely known, but a regular expression with a global flag cannot be used indefinitely. It's due to the behavior that after a first successful match, the lastIndex will increase and consecutive searches will yield no matches. To bypass the check, players could simpl

```js
const forbidden_sbx = /allow-same-origin/ig;
...
for(const value of e.data.sandbox){
    if(forbidden_sbx.test(value) || !iframe.sandbox.supports(value)){
        console.error(`Unsupported value: ${value}`);
        continue;
    }
    iframe.sandbox.add(value);
}
```

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/web-postviewer2/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/web-postviewer2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

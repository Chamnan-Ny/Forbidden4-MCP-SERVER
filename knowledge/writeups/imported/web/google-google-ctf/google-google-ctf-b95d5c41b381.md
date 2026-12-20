# Postviewer v5² Writeup by @terjanq

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-98C7B2FB39170C8B`
> Repository: google/google-ctf
> Original path: 2025/quals/web-postviewer5/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/web-postviewer5/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** 2025
**Difficulty:** 

## Description

The challenge had a couple of different functionalities, which are briefly described in this section.

## Concept

The challenge had a couple of different functionalities, which are briefly described in this section.

## Objective

Reproduce the documented solution for Postviewer v5² Writeup by @terjanq and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SafeContentFrame TL;DR
- Race Condition
- Race Condition (command 2)
- Race Condition (command 3)

## Tools

file

## Phases

### analysis: SafeContentFrame TL;DR

The important aspects of how the key component (shim iframe) of the SafeContentFrame works are the following: 1. The shim iframe is hosted on a secure origin in the form of https://-h748636364.scf.usercontent.goog/google-ctf/shim.html?origin=https://postviewer5.com. 2. The is calculated as sha256("google-ctf" + "$@#|" + salt + "$@#|" + "https://postviewer5.com");, where salt is transmitted in the postMessage, its puprose is explained later. 3. The shim iframe performs various integrity checks an

Documented artifact:

  onmessage = evt => {
    if(originFromUrl === evt.origin
      && VERIFY_HASH(hashFromUrl, productFromUrl, originFromUrl, evt.data.salt)
    ){
      var blob = new Blob([evt.data.body], evt.data.mimeType);
      evt.ports[0].postMessage("Reloading iframe");
      location.replace(URL.createObjectURL(blob));
    }
  }

### analysis: Race Condition

The race condition to leak the salt is quite easy to win for cached files. Imagine the following file: In cached mode, its secure origin will always be the same. Imagine sharing this file 100 times in rapid succession via the postMessage functionality. The application will schedule 100 distinct onload events, and for each one, it will send postMessage({body, mimeType, salt}, iframeOrigin) to the shared iframe. The application only removes the onload event listener after receiving the Reloading i

Documented artifact:
onmessage=e=>leak(e.data.salt)

### analysis: Race Condition (command 2)

The race condition to leak the salt is quite easy to win for cached files. Imagine the following file: In cached mode, its secure origin will always be the same. Imagine sharing this file 100 times in rapid succession via the postMessage functionality. The application will schedule 100 distinct onload events, and for each one, it will send postMessage({body, mimeType, salt}, iframeOrigin) to the shared iframe. The application only removes the onload event listener after receiving the Reloading i

Documented artifact:
1. share(file, cached=true)
2. share(file, cached=true)
...
99. share(file, cached=true)
100. share(file, cached=true)

### analysis: Race Condition (command 3)

The race condition to leak the salt is quite easy to win for cached files. Imagine the following file: In cached mode, its secure origin will always be the same. Imagine sharing this file 100 times in rapid succession via the postMessage functionality. The application will schedule 100 distinct onload events, and for each one, it will send postMessage({body, mimeType, salt}, iframeOrigin) to the shared iframe. The application only removes the onload event listener after receiving the Reloading i

Documented artifact:
1. share(file, cached=false)
2. // some timeout
3. iframe.location = "blob: onload=()=>window.history.back()"

### analysis: Race Condition in Firefox

Winning the race in Firefox was easier. For some reason, if the challenge's process is slowed down, the Reloading iframe event is executed after the onload listener which means the only thing teams had to figure out was how to slow down the process. This snippet won the race with almost 100% accuracy. You can read the full exploit in exploit-firefox.html, but it's almost the same as the Chrome one, with the difference being in the above part.

```javascript
const buff = new Uint8Array(3e7);
    shareFile(blobSalt, 'blobsalt');
    // delay around 2.5s
    appWin.postMessage({ type: buff  }, '*', [buff.buffer])

    window.interval = setInterval(() => {
      const buff = new Uint8Array(2e7);
      appWin.postMessage({ type: buff  }, '*', [buff.buffer])
    }, 100);

    setTimeout(()=>{
      clearInterval(window.interval);
    }, 3_000)
```

## Source

- Repository: `google/google-ctf`
- Path: `2025/quals/web-postviewer5/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/web-postviewer5/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

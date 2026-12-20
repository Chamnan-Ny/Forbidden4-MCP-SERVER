---
id: challenge-xs-search-xs-leaks-6a5563
name: XS-Search/XS-Leaks
description: This technique is just like the previous one, but the attacker will also force some action to take a relevant amount time when the answer is positive or negative and measure that time. {% content-ref url="xs-search/performance.now-+-force-heavy-task.md" %} performance.now-+-force-heavy-task.md {% endcontent-ref %}
category: web
triggers: [xs-search xs-leaks, xss, unknown, xs-search, xs-leaks]
tools: [file]
artifacts: [.log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-5adcbe102a6e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# XS-Search/XS-Leaks

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-5adcbe102a6e.json` (`TECH-6193D2462B6D6061`)
**Source validation:** `imported`

## When to use

- XS-Search/XS-Leaks
- xss
- Unknown

## Steps

### 1. Onload/Onerror

Inclusion Methods: Frames, HTML Elements Detectable Difference: Status Code More info: https://www.usenix.org/conference/usenixsecurity19/presentation/staicu, https://xsleaks.dev/docs/attacks/error-events/ Summary: if trying to load a resource onerror/onload events are triggered with the resource is loaded successfully/unsuccessfully it's possible to figure out the status code. Code example: https://xsinator.com/testing.html#Event%20Handler%20Leak%20(Script)) {% content-ref url="cookie-bomb-+-on Documented artifact:

### 2. Sandboxed Frame Timing + onload

Inclusion Methods: Frames Detectable Difference: Timing (generally due to Page Content, Status Code) More info: https://xsleaks.dev/docs/attacks/timing-attacks/network-timing/#sandboxed-frame-timing-attacks Summary: The performance.now() API can be used to measure how much time it takes to perform a request. Other clocks could be used. Code Example: https://xsleaks.dev/docs/attacks/timing-attacks/network-timing/#sandboxed-frame-timing-attacks It has been observed that in the absence of Framing P

```bash
// Example of an iframe with the sandbox attribute
```

### 3. Media Error

Inclusion Methods: HTML Elements (Video, Audio) Detectable Difference: Status Code More info: https://bugs.chromium.org/p/chromium/issues/detail?id=828265 Summary: In Firefox is possible to accurately leak a cross-origin request’s status code. Code Example: https://jsbin.com/nejatopusi/1/edit?html,css,js,output The MediaError interface's message property uniquely identifies resources that load successfully with a distinct string. An attacker can exploit this feature by observing the message cont

```bash
// Code saved here in case it dissapear from the link
// Based on MDN MediaError example: https://mdn.github.io/dom-examples/media/mediaerror/
window.addEventListener("load", startup, false);
function displayErrorMessage(msg) {
  document.getElementById("log").innerHTML += msg;
}

function startup() {
  let audioElement = document.getElementById("audio");
 // "https://mdn.github.io/dom-examples/media/mediaerror/assets/good.mp3";
  document.getElementById("startTest").addEventListener("click", function() {
    audioElement.src = document.getElementById("testUrl").value;
  }, false);
  // Create the event handler
  var errHandler = function() {
    let err = this.error;    
    let message = err.message;
    let status = "";
    
    // Chrome error.message when the request loads successfully: "DEMUXER_ERROR_COULD_NOT_OPEN: FFmpegDemuxer: open context failed"
    // Firefox error.message when the request loads successfully: "Failed to init decoder"
    if((message.indexOf("DEMUXER_ERROR_COULD_NOT_OPEN") != -1) || (message.indexOf("Failed to init decoder") != -1)){
      status = "Success";
    }else{
      status = "Error";
    }
    displayErrorMessage("Status: " + status + " (Error code:" + err.code + " / Error Message: " + err.message + ")");
  };
  audioElement.onerror = errHandler;
}
```

**Expected:** output The MediaError interface's message property uniquely identifies resources that load successfully with a distinct string.

### 4. History Length with same URL

Inclusion Methods: Frames, Pop-ups Detectable Difference: If URL is the same as the guessed one Summary: It's possible to guess if the location of a frame/popup is in an specific URL abusing the history length. Code Example: Below An attacker could use JavaScript code to manipulate the frame/pop-up location to a guessed one and immediately change it to about:blank. If the history length increased it means the URL was correct and it had time to increase because the URL isn't reloaded if it's the

```bash
async function debug(win, url) {
    win.location = url + '#aaa';
    win.location = 'about:blank';
    await new Promise(r => setTimeout(r, 500));
    return win.history.length;
}

win = window.open("https://example.com/?a=b");
await new Promise(r => setTimeout(r, 2000));
console.log(await debug(win, "https://example.com/?a=c"));

win.close();
win = window.open("https://example.com/?a=b");
await new Promise(r => setTimeout(r, 2000));
console.log(await debug(win, "https://example.com/?a=b"));
```

### 5. Image Lazy Loading

If you need to exfiltrate content and you can add HTML previous to the secret you should check the common dangling markup techniques.\ However, if for whatever reason you MUST do it char by char (maybe the communication is via a cache hit) you can use this trick. Images in HTML has a "loading" attribute whose value can be "lazy". In that case, the image will be loaded when it's viewed and not while the page is loading: Therefore, what you can do is to add a lot of junk chars (For example thousan Documented artifact:

### 6. Scroll-to-text-fragment

However, you make the bot access the page with something like So the web page will be something like: https://victim.com/post.html#:~:text=SECR Where post.html contains the attacker junk chars and lazy load image and then the secret of the bot is added. What this text will do is to make the bot access any text in the page that contains the text SECR. As that text is the secret and it's just below the image, the image will only load if the guessed secret is correct. So there you have your oracle Documented artifact: #:~:text=SECR

### 7. CSS ReDoS

If jQuery(location.hash) is used, it's possible to find out via timing if some HTML content exists, this is because if the selector main[id='site-main'] doesn't match it doesn't need to check the rest of the selectors:

```bash
$("*:has(*:has(*:has(*)) *:has(*:has(*:has(*))) *:has(*:has(*:has(*)))) main[id='site-main']")
```

### 8. Onload/Onerror

Inclusion Methods: Frames, HTML Elements Detectable Difference: Status Code More info: https://www.usenix.org/conference/usenixsecurity19/presentation/staicu, https://xsleaks.dev/docs/attacks/error-events/ Summary: if trying to load a resource onerror/onload events are triggered with the resource is loaded successfully/unsuccessfully it's possible to figure out the status code. Code example: https://xsinator.com/testing.html#Event%20Handler%20Leak%20(Script)) {% content-ref url="xs-search/cookie Documented artifact:

## Placeholders to review

`MDN`, `DEMUXER_ERROR_COULD_NOT_OPEN`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

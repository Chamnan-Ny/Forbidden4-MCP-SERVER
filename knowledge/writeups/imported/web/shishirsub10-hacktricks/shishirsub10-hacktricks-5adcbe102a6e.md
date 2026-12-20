# XS-Search/XS-Leaks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6193D2462B6D6061`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/xs-search/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xs-search/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

This technique is just like the previous one, but the attacker will also force some action to take a relevant amount time when the answer is positive or negative and measure that time. {% content-ref url="xs-search/performance.now-+-force-heavy-task.md" %} performance.now-+-force-heavy-task.md {% endcontent-ref %}

## Concept

This technique is just like the previous one, but the attacker will also force some action to take a relevant amount time when the answer is positive or negative and measure that time. {% content-ref url="xs-search/performance.now-+-force-heavy-task.md" %} performance.now-+-force-heavy-task.md {% endcontent-ref %}

## Objective

Reproduce the documented solution for XS-Search/XS-Leaks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Event Handler: A classical leak technique in XS-Leaks, where event handlers like onload and onerror provide insights about resource loading success or failure.
- Error Messages: JavaScript exceptions or special error pages can provide leak information either directly from the error message or by differentiating between its presence and abse
- Global Limits: Physical limitations of a browser, like memory capacity or other enforced browser limits, can signal when a threshold is reached, serving as a leak technique.
- Global State: Detectable interactions with browsers' global states (e.g., the History interface) can be exploited. For instance, the number of entries in a browser's history can of
- Performance API: This API provides performance details of the current page, including network timing for the document and loaded resources, enabling inferences about requested reso
- Readable Attributes: Some HTML attributes are readable cross-origin and can be used as a leak technique. For instance, the window.frame.length property allows JavaScript to count t

## Tools

file

## Phases

### analysis: Onload/Onerror

Inclusion Methods: Frames, HTML Elements Detectable Difference: Status Code More info: https://www.usenix.org/conference/usenixsecurity19/presentation/staicu, https://xsleaks.dev/docs/attacks/error-events/ Summary: if trying to load a resource onerror/onload events are triggered with the resource is loaded successfully/unsuccessfully it's possible to figure out the status code. Code example: https://xsinator.com/testing.html#Event%20Handler%20Leak%20(Script)) {% content-ref url="cookie-bomb-+-on

Documented artifact:

### exploitation: Sandboxed Frame Timing + onload

Inclusion Methods: Frames Detectable Difference: Timing (generally due to Page Content, Status Code) More info: https://xsleaks.dev/docs/attacks/timing-attacks/network-timing/#sandboxed-frame-timing-attacks Summary: The performance.now() API can be used to measure how much time it takes to perform a request. Other clocks could be used. Code Example: https://xsleaks.dev/docs/attacks/timing-attacks/network-timing/#sandboxed-frame-timing-attacks It has been observed that in the absence of Framing P

```javascript
// Example of an iframe with the sandbox attribute
```

### analysis: Media Error

Inclusion Methods: HTML Elements (Video, Audio) Detectable Difference: Status Code More info: https://bugs.chromium.org/p/chromium/issues/detail?id=828265 Summary: In Firefox is possible to accurately leak a cross-origin request’s status code. Code Example: https://jsbin.com/nejatopusi/1/edit?html,css,js,output The MediaError interface's message property uniquely identifies resources that load successfully with a distinct string. An attacker can exploit this feature by observing the message cont

```javascript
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

### analysis: History Length with same URL

Inclusion Methods: Frames, Pop-ups Detectable Difference: If URL is the same as the guessed one Summary: It's possible to guess if the location of a frame/popup is in an specific URL abusing the history length. Code Example: Below An attacker could use JavaScript code to manipulate the frame/pop-up location to a guessed one and immediately change it to about:blank. If the history length increased it means the URL was correct and it had time to increase because the URL isn't reloaded if it's the

```javascript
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

### analysis: Image Lazy Loading

If you need to exfiltrate content and you can add HTML previous to the secret you should check the common dangling markup techniques.\ However, if for whatever reason you MUST do it char by char (maybe the communication is via a cache hit) you can use this trick. Images in HTML has a "loading" attribute whose value can be "lazy". In that case, the image will be loaded when it's viewed and not while the page is loading: Therefore, what you can do is to add a lot of junk chars (For example thousan

Documented artifact:

### analysis: Scroll-to-text-fragment

However, you make the bot access the page with something like So the web page will be something like: https://victim.com/post.html#:~:text=SECR Where post.html contains the attacker junk chars and lazy load image and then the secret of the bot is added. What this text will do is to make the bot access any text in the page that contains the text SECR. As that text is the secret and it's just below the image, the image will only load if the guessed secret is correct. So there you have your oracle

Documented artifact:
#:~:text=SECR

### analysis: CSS ReDoS

If jQuery(location.hash) is used, it's possible to find out via timing if some HTML content exists, this is because if the selector main[id='site-main'] doesn't match it doesn't need to check the rest of the selectors:

```javascript
$("*:has(*:has(*:has(*)) *:has(*:has(*:has(*))) *:has(*:has(*:has(*)))) main[id='site-main']")
```

### analysis: Onload/Onerror

Inclusion Methods: Frames, HTML Elements Detectable Difference: Status Code More info: https://www.usenix.org/conference/usenixsecurity19/presentation/staicu, https://xsleaks.dev/docs/attacks/error-events/ Summary: if trying to load a resource onerror/onload events are triggered with the resource is loaded successfully/unsuccessfully it's possible to figure out the status code. Code example: https://xsinator.com/testing.html#Event%20Handler%20Leak%20(Script)) {% content-ref url="xs-search/cookie

Documented artifact:

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/xs-search/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xs-search/README.md
- Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xs-search.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

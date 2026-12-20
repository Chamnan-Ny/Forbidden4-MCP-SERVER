# DOM XSS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-76F79A85E983BD0A`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/xss-cross-site-scripting/dom-xss.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xss-cross-site-scripting/dom-xss.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

DOM vulnerabilities occur when data from attacker-controlled sources (like location.search, document.referrer, or document.cookie) is unsafely transferred to sinks. Sinks are functions or objects (e.g., eval(), document.body.innerHTML) that can execute or render harmful content if given malicious data. Sources are inputs that can be manipulated by attackers, including URLs, cookies, and web messages. Sinks are potentially dangerous endpoints where malicious data can lead to adverse effects, such as script execution. The risk arises when data flows from a source to a sink without proper validation or sanitation, enabling attacks like XSS. {% hint style="info" %} You can find a more updated li

## Concept

DOM vulnerabilities occur when data from attacker-controlled sources (like location.search, document.referrer, or document.cookie) is unsafely transferred to sinks. Sinks are functions or objects (e.g., eval(), document.body.innerHTML) that can execute or render harmful content if given malicious data. Sources are inputs that can be manipulated by attackers, including URLs, cookies, and web messages. Sinks are potentially dangerous endpoints where malicious data can lead to adverse effects, such as script execution. The risk arises when data flows from a source to a sink without proper validation or sanitation, enabling attacks like XSS. {% hint style="info" %} You can find a more updated li

## Objective

Reproduce the documented solution for DOM XSS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- DOM Vulnerabilities
- Open Redirect
- Cookie manipulation
- JavaScript Injection

## Tools

file

## Phases

### analysis: DOM Vulnerabilities

DOM vulnerabilities occur when data from attacker-controlled sources (like location.search, document.referrer, or document.cookie) is unsafely transferred to sinks. Sinks are functions or objects (e.g., eval(), document.body.innerHTML) that can execute or render harmful content if given malicious data. Sources are inputs that can be manipulated by attackers, including URLs, cookies, and web messages. Sinks are potentially dangerous endpoints where malicious data can lead to adverse effects, such

```javascript
document.URL
document.documentURI
document.URLUnencoded
document.baseURI
location
document.cookie
document.referrer
window.name
history.pushState
history.replaceState
localStorage
sessionStorage
IndexedDB (mozIndexedDB, webkitIndexedDB, msIndexedDB)
Database
```

### analysis: Open Redirect

From: https://portswigger.net/web-security/dom-based/open-redirection Open redirect vulnerabilities in the DOM occur when a script writes data, which an attacker can control, into a sink capable of initiating navigation across domains. It's crucial to understand that executing arbitrary code, such as javascript:alert(1), is possible if you have control over the start of the URL where the redirection occurs. Sinks:

```javascript
location
location.host
location.hostname
location.href
location.pathname
location.search
location.protocol
location.assign()
location.replace()
open()
domElem.srcdoc
XMLHttpRequest.open()
XMLHttpRequest.send()
jQuery.ajax()
$.ajax()
```

### analysis: Cookie manipulation

From: https://portswigger.net/web-security/dom-based/cookie-manipulation DOM-based cookie-manipulation vulnerabilities occur when a script incorporates data, which can be controlled by an attacker, into the value of a cookie. This vulnerability can lead to unexpected behavior of the webpage if the cookie is utilized within the site. Additionally, it can be exploited to carry out a session fixation attack if the cookie is involved in tracking user sessions. The primary sink associated with this v

```javascript
document.cookie
```

### exploitation: JavaScript Injection

From: https://portswigger.net/web-security/dom-based/javascript-injection DOM-based JavaScript injection vulnerabilities are created when a script runs data, which can be controlled by an attacker, as JavaScript code. Sinks:

```javascript
eval()
Function() constructor
setTimeout()
setInterval()
setImmediate()
execCommand()
execScript()
msSetImmediate()
range.createContextualFragment()
crypto.generateCRMFRequest()
```

### analysis: Document-domain manipulation

From: https://portswigger.net/web-security/dom-based/document-domain-manipulation Document-domain manipulation vulnerabilities occur when a script sets the document.domain property using data that an attacker can control. The document.domain property plays a key role in the enforcement of the same-origin policy by browsers. When two pages from different origins set their document.domain to the same value, they can interact without restrictions. Although browsers impose certain limits on the valu

```javascript
document.domain
```

### analysis: Link manipulation

From: https://portswigger.net/web-security/dom-based/link-manipulation DOM-based link-manipulation vulnerabilities arise when a script writes attacker-controllable data to a navigation target within the current page, such as a clickable link or the submission URL of a form. Sinks:

```javascript
someDOMElement.href
someDOMElement.src
someDOMElement.action
```

### analysis: Ajax request manipulation

From: https://portswigger.net/web-security/dom-based/ajax-request-header-manipulation Ajax request manipulation vulnerabilities arise when a script writes attacker-controllable data into an Ajax request that is issued using an XmlHttpRequest object. Sinks:

```javascript
XMLHttpRequest.setRequestHeader()
XMLHttpRequest.open()
XMLHttpRequest.send()
jQuery.globalEval()
$.globalEval()
```

### analysis: Local file-path manipulation

From: https://portswigger.net/web-security/dom-based/local-file-path-manipulation Local file-path manipulation vulnerabilities arise when a script passes attacker-controllable data to a file-handling API as the filename parameter. This vulnerability can be exploited by an attacker to construct a URL that, if visited by another user, could lead to the user's browser opening or writing an arbitrary local file. Sinks:

```javascript
FileReader.readAsArrayBuffer()
FileReader.readAsBinaryString()
FileReader.readAsDataURL()
FileReader.readAsText()
FileReader.readAsFile()
FileReader.root.getFile()
FileReader.root.getFile()
```

### exploitation: Client-Side SQl injection

From: https://portswigger.net/web-security/dom-based/client-side-sql-injection Client-side SQL-injection vulnerabilities occur when a script incorporates attacker-controllable data into a client-side SQL query in an unsafe way. Sinks:

```javascript
executeSql()
```

### analysis: HTML5-storage manipulation

From: https://portswigger.net/web-security/dom-based/html5-storage-manipulation HTML5-storage manipulation vulnerabilities arise when a script stores attacker-controllable data in the web browser's HTML5 storage (localStorage or sessionStorage). While this action is not inherently a security vulnerability, it becomes problematic if the application subsequently reads the stored data and processes it unsafely. This could allow an attacker to leverage the storage mechanism to conduct other DOM-base

```javascript
sessionStorage.setItem()
localStorage.setItem()
```

### exploitation: XPath injection

From: https://portswigger.net/web-security/dom-based/client-side-xpath-injection DOM-based XPath-injection vulnerabilities occur when a script incorporates attacker-controllable data into an XPath query. Sinks:

```javascript
document.evaluate()
someDOMElement.evaluate()
```

### exploitation: Client-side JSON injection

From: https://portswigger.net/web-security/dom-based/client-side-json-injection DOM-based JSON-injection vulnerabilities occur when a script incorporates attacker-controllable data into a string that is parsed as a JSON data structure and then processed by the application. Sinks:

```javascript
JSON.parse()
jQuery.parseJSON()
$.parseJSON()
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/xss-cross-site-scripting/dom-xss.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xss-cross-site-scripting/dom-xss.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

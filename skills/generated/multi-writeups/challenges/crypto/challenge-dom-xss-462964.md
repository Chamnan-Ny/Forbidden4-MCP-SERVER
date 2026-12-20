---
id: challenge-dom-xss-462964
name: DOM XSS
description: DOM vulnerabilities occur when data from attacker-controlled sources (like location.search, document.referrer, or document.cookie) is unsafely transferred to sinks. Sinks are functions or objects (e.g., eval(), document.body.innerHTML) that can execute or render harmful content if given malicious data. Sources are inputs that can be manipulated by attackers, including URLs, cookies, and web messages. Sinks are potentially dangerous endpoints where malicious data can lead to adverse effects, such as script execution. The risk arises when data flows from a source to a sink without proper validat
category: crypto
triggers: [dom xss, general, unknown, dom, xss]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-1fca2ad721b6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DOM XSS

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-1fca2ad721b6.json` (`TECH-76F79A85E983BD0A`)
**Source validation:** `imported`

## When to use

- DOM XSS
- general
- Unknown

## Steps

### 1. DOM Vulnerabilities

DOM vulnerabilities occur when data from attacker-controlled sources (like location.search, document.referrer, or document.cookie) is unsafely transferred to sinks. Sinks are functions or objects (e.g., eval(), document.body.innerHTML) that can execute or render harmful content if given malicious data. Sources are inputs that can be manipulated by attackers, including URLs, cookies, and web messages. Sinks are potentially dangerous endpoints where malicious data can lead to adverse effects, such

```bash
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

### 2. Open Redirect

From: https://portswigger.net/web-security/dom-based/open-redirection Open redirect vulnerabilities in the DOM occur when a script writes data, which an attacker can control, into a sink capable of initiating navigation across domains. It's crucial to understand that executing arbitrary code, such as javascript:alert(1), is possible if you have control over the start of the URL where the redirection occurs. Sinks:

```bash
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

### 3. Cookie manipulation

From: https://portswigger.net/web-security/dom-based/cookie-manipulation DOM-based cookie-manipulation vulnerabilities occur when a script incorporates data, which can be controlled by an attacker, into the value of a cookie. This vulnerability can lead to unexpected behavior of the webpage if the cookie is utilized within the site. Additionally, it can be exploited to carry out a session fixation attack if the cookie is involved in tracking user sessions. The primary sink associated with this v

```bash
document.cookie
```

### 4. JavaScript Injection

From: https://portswigger.net/web-security/dom-based/javascript-injection DOM-based JavaScript injection vulnerabilities are created when a script runs data, which can be controlled by an attacker, as JavaScript code. Sinks:

```bash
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

### 5. Document-domain manipulation

From: https://portswigger.net/web-security/dom-based/document-domain-manipulation Document-domain manipulation vulnerabilities occur when a script sets the document.domain property using data that an attacker can control. The document.domain property plays a key role in the enforcement of the same-origin policy by browsers. When two pages from different origins set their document.domain to the same value, they can interact without restrictions. Although browsers impose certain limits on the valu

```bash
document.domain
```

### 6. Link manipulation

From: https://portswigger.net/web-security/dom-based/link-manipulation DOM-based link-manipulation vulnerabilities arise when a script writes attacker-controllable data to a navigation target within the current page, such as a clickable link or the submission URL of a form. Sinks:

```bash
someDOMElement.href
someDOMElement.src
someDOMElement.action
```

### 7. Ajax request manipulation

From: https://portswigger.net/web-security/dom-based/ajax-request-header-manipulation Ajax request manipulation vulnerabilities arise when a script writes attacker-controllable data into an Ajax request that is issued using an XmlHttpRequest object. Sinks:

```bash
XMLHttpRequest.setRequestHeader()
XMLHttpRequest.open()
XMLHttpRequest.send()
jQuery.globalEval()
$.globalEval()
```

### 8. Local file-path manipulation

From: https://portswigger.net/web-security/dom-based/local-file-path-manipulation Local file-path manipulation vulnerabilities arise when a script passes attacker-controllable data to a file-handling API as the filename parameter. This vulnerability can be exploited by an attacker to construct a URL that, if visited by another user, could lead to the user's browser opening or writing an arbitrary local file. Sinks:

```bash
FileReader.readAsArrayBuffer()
FileReader.readAsBinaryString()
FileReader.readAsDataURL()
FileReader.readAsText()
FileReader.readAsFile()
FileReader.root.getFile()
FileReader.root.getFile()
```

### 9. Client-Side SQl injection

From: https://portswigger.net/web-security/dom-based/client-side-sql-injection Client-side SQL-injection vulnerabilities occur when a script incorporates attacker-controllable data into a client-side SQL query in an unsafe way. Sinks:

```bash
executeSql()
```

### 10. HTML5-storage manipulation

From: https://portswigger.net/web-security/dom-based/html5-storage-manipulation HTML5-storage manipulation vulnerabilities arise when a script stores attacker-controllable data in the web browser's HTML5 storage (localStorage or sessionStorage). While this action is not inherently a security vulnerability, it becomes problematic if the application subsequently reads the stored data and processes it unsafely. This could allow an attacker to leverage the storage mechanism to conduct other DOM-base

```bash
sessionStorage.setItem()
localStorage.setItem()
```

### 11. XPath injection

From: https://portswigger.net/web-security/dom-based/client-side-xpath-injection DOM-based XPath-injection vulnerabilities occur when a script incorporates attacker-controllable data into an XPath query. Sinks:

```bash
document.evaluate()
someDOMElement.evaluate()
```

### 12. Client-side JSON injection

From: https://portswigger.net/web-security/dom-based/client-side-json-injection DOM-based JSON-injection vulnerabilities occur when a script incorporates attacker-controllable data into a string that is parsed as a JSON data structure and then processed by the application. Sinks:

```bash
JSON.parse()
jQuery.parseJSON()
$.parseJSON()
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

# Content Security Policy (CSP) Bypass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-94786661A42D0CBF`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/content-security-policy-csp-bypass/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/content-security-policy-csp-bypass/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Content Security Policy (CSP) is recognized as a browser technology, primarily aimed at shielding against attacks such as cross-site scripting (XSS). It functions by defining and detailing paths and sources from which resources can be securely loaded by the browser. These resources encompass a range of elements such as images, frames, and JavaScript. For instance, a policy might permit the loading and execution of resources from the same domain (self), including inline resources and the execution of string code through functions like eval, setTimeout, or setInterval. Implementation of CSP is conducted through response headers or by incorporating meta elements into the HTML page. Following th

## Concept

Content Security Policy (CSP) is recognized as a browser technology, primarily aimed at shielding against attacks such as cross-site scripting (XSS). It functions by defining and detailing paths and sources from which resources can be securely loaded by the browser. These resources encompass a range of elements such as images, frames, and JavaScript. For instance, a policy might permit the loading and execution of resources from the same domain (self), including inline resources and the execution of string code through functions like eval, setTimeout, or setInterval. Implementation of CSP is conducted through response headers or by incorporating meta elements into the HTML page. Following th

## Objective

Reproduce the documented solution for Content Security Policy (CSP) Bypass and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What is CSP
- Defining Resources
- Sources
- 'unsafe-inline'

## Tools

file, git

## Phases

### analysis: What is CSP

Content Security Policy (CSP) is recognized as a browser technology, primarily aimed at shielding against attacks such as cross-site scripting (XSS). It functions by defining and detailing paths and sources from which resources can be securely loaded by the browser. These resources encompass a range of elements such as images, frames, and JavaScript. For instance, a policy might permit the loading and execution of resources from the same domain (self), including inline resources and the executio

Documented artifact:

**Expected:** Content-Security-policy: default-src 'self'; img-src 'self' allowed-website.com; style-src 'self';

### exploitation: Defining Resources

CSP restricts the origins for loading both active and passive content, controlling aspects like inline JavaScript execution and the use of eval(). An example policy is:

```bash
default-src 'none';
img-src 'self';
script-src 'self' https://code.jquery.com;
style-src 'self';
report-uri /cspreport
font-src 'self' https://addons.cdn.mozilla.net;
frame-src 'self' https://ic.paypal.com https://paypal.com;
media-src https://videos.cdn.mozilla.net;
object-src 'none';
```

### exploitation: Sources

: Allows all URLs except those with data:, blob:, filesystem: schemes. 'self': Allows loading from the same domain. 'data': Allows resources to be loaded via the data scheme (e.g., Base64 encoded images). 'none': Blocks loading from any source. 'unsafe-eval': Allows the use of eval() and similar methods, not recommended for security reasons. 'unsafe-hashes': Enables specific inline event handlers. 'unsafe-inline': Allows the use of inline resources like inline or , not recommended for security r

Documented artifact:

### analysis: 'unsafe-inline'

Working payload: "/>alert(1);

Documented artifact:
Content-Security-Policy: script-src https://google.com 'unsafe-inline';

### analysis: 'unsafe-eval'

{% hint style="danger" %} This is not working, for more info check this. {% endhint %} Working payload:

Documented artifact:
Content-Security-Policy: script-src https://google.com 'unsafe-eval';

### analysis: 'unsafe-eval' (command 2)

{% hint style="danger" %} This is not working, for more info check this. {% endhint %} Working payload:

Documented artifact:

### analysis: Wildcard (\*)

Working payload:

Documented artifact:
Content-Security-Policy: script-src 'self' https://google.com https: data *;

### analysis: Wildcard (\*) (command 2)

Working payload:

Documented artifact:
"/>'>
"/>'>

### analysis: Lack of object-src and default-src

{% hint style="danger" %} It looks like this is not longer working {% endhint %} Working payloads:

Documented artifact:
Content-Security-Policy: script-src 'self' ;

### analysis: Lack of object-src and default-src (command 2)

{% hint style="danger" %} It looks like this is not longer working {% endhint %} Working payloads:

Documented artifact:

">'>

### exploitation: File Upload + 'self'

If you can upload a JS file you can bypass this CSP: Working payload: However, it's highly probable that the server is validating the uploaded file and will only allow you to upload determined type of files. Moreover, even if you could upload a JS code inside a file using an extension accepted by the server (like: _script.png_) this won't be enough because some servers like apache server select MIME type of the file based on the extension and browsers like Chrome will reject to execute Javascrip

Documented artifact:
Content-Security-Policy: script-src 'self';  object-src 'none' ;

### exploitation: File Upload + 'self' (command 2)

If you can upload a JS file you can bypass this CSP: Working payload: However, it's highly probable that the server is validating the uploaded file and will only allow you to upload determined type of files. Moreover, even if you could upload a JS code inside a file using an extension accepted by the server (like: _script.png_) this won't be enough because some servers like apache server select MIME type of the file based on the extension and browsers like Chrome will reject to execute Javascrip

Documented artifact:
"/>'>

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/content-security-policy-csp-bypass/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/content-security-policy-csp-bypass/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

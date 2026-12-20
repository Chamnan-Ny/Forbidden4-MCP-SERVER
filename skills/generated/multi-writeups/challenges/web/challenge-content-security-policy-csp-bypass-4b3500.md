---
id: challenge-content-security-policy-csp-bypass-4b3500
name: Content Security Policy (CSP) Bypass
description: Content Security Policy (CSP) is recognized as a browser technology, primarily aimed at shielding against attacks such as cross-site scripting (XSS). It functions by defining and detailing paths and sources from which resources can be securely loaded by the browser. These resources encompass a range of elements such as images, frames, and JavaScript. For instance, a policy might permit the loading and execution of resources from the same domain (self), including inline resources and the execution of string code through functions like eval, setTimeout, or setInterval. Implementation of CSP is c
category: web
triggers: [content security policy csp bypass, sql_injection, unknown, content, security, policy, csp, bypass]
tools: [file, git]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-d2b38c6dd94f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Content Security Policy (CSP) Bypass

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-d2b38c6dd94f.json` (`TECH-94786661A42D0CBF`)
**Source validation:** `imported`

## When to use

- Content Security Policy (CSP) Bypass
- sql_injection
- Unknown

## Steps

### 1. What is CSP

Content Security Policy (CSP) is recognized as a browser technology, primarily aimed at shielding against attacks such as cross-site scripting (XSS). It functions by defining and detailing paths and sources from which resources can be securely loaded by the browser. These resources encompass a range of elements such as images, frames, and JavaScript. For instance, a policy might permit the loading and execution of resources from the same domain (self), including inline resources and the executio Documented artifact:

**Expected:** Content-Security-policy: default-src 'self'; img-src 'self' allowed-website.com; style-src 'self';

### 2. Defining Resources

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

### 3. Sources

: Allows all URLs except those with data:, blob:, filesystem: schemes. 'self': Allows loading from the same domain. 'data': Allows resources to be loaded via the data scheme (e.g., Base64 encoded images). 'none': Blocks loading from any source. 'unsafe-eval': Allows the use of eval() and similar methods, not recommended for security reasons. 'unsafe-hashes': Enables specific inline event handlers. 'unsafe-inline': Allows the use of inline resources like inline or , not recommended for security r Documented artifact:

### 4. 'unsafe-inline'

Working payload: "/>alert(1); Documented artifact: Content-Security-Policy: script-src https://google.com 'unsafe-inline';

### 5. 'unsafe-eval'

{% hint style="danger" %} This is not working, for more info check this. {% endhint %} Working payload: Documented artifact: Content-Security-Policy: script-src https://google.com 'unsafe-eval';

### 6. 'unsafe-eval' (command 2)

{% hint style="danger" %} This is not working, for more info check this. {% endhint %} Working payload: Documented artifact:

### 7. Wildcard (\*)

Working payload: Documented artifact: Content-Security-Policy: script-src 'self' https://google.com https: data *;

### 8. Wildcard (\*) (command 2)

Working payload: Documented artifact: "/>'> "/>'>

### 9. Lack of object-src and default-src

{% hint style="danger" %} It looks like this is not longer working {% endhint %} Working payloads: Documented artifact: Content-Security-Policy: script-src 'self' ;

### 10. Lack of object-src and default-src (command 2)

{% hint style="danger" %} It looks like this is not longer working {% endhint %} Working payloads: Documented artifact: ">'>

### 11. File Upload + 'self'

If you can upload a JS file you can bypass this CSP: Working payload: However, it's highly probable that the server is validating the uploaded file and will only allow you to upload determined type of files. Moreover, even if you could upload a JS code inside a file using an extension accepted by the server (like: _script.png_) this won't be enough because some servers like apache server select MIME type of the file based on the extension and browsers like Chrome will reject to execute Javascrip Documented artifact: Content-Security-Policy: script-src 'self'; object-src 'none' ;

### 12. File Upload + 'self' (command 2)

If you can upload a JS file you can bypass this CSP: Working payload: However, it's highly probable that the server is validating the uploaded file and will only allow you to upload determined type of files. Moreover, even if you could upload a JS code inside a file using an extension accepted by the server (like: _script.png_) this won't be enough because some servers like apache server select MIME type of the file based on the extension and browsers like Chrome will reject to execute Javascrip Documented artifact: "/>'>

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

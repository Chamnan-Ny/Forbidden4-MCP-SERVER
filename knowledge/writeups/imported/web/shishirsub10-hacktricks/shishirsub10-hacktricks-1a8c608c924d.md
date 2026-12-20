# Special HTTP headers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7D39B6ED6CEE5B6F`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-web/special-http-headers.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/special-http-headers.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

https://github.com/danielmiessler/SecLists/tree/master/Miscellaneous/web/http-request-headers https://github.com/rfc-st/humble

## Concept

https://github.com/danielmiessler/SecLists/tree/master/Miscellaneous/web/http-request-headers https://github.com/rfc-st/humble

## Objective

Reproduce the documented solution for Special HTTP headers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Downloads
- Trusted Types
- Trusted Types** (command 2)
- X-Content-Type-Options

## Tools

strings, file

## Phases

### analysis: Downloads

The Content-Disposition header in HTTP responses directs whether a file should be displayed inline (within the webpage) or treated as an attachment (downloaded). For instance: This means the file named "filename.jpg" is intended to be downloaded and saved.

Documented artifact:
Content-Disposition: attachment; filename="filename.jpg"

### analysis: **Trusted Types**

By enforcing Trusted Types through CSP, applications can be protected against DOM XSS attacks. Trusted Types ensure that only specifically crafted objects, compliant with established security policies, can be used in dangerous web API calls, thereby securing JavaScript code by default.

```javascript
// Feature detection
if (window.trustedTypes && trustedTypes.createPolicy) {
  // Name and create a policy
  const policy = trustedTypes.createPolicy('escapePolicy', {
    createHTML: str => str.replace(/\/g, '&gt;');
  });
}
```

### analysis: **Trusted Types** (command 2)

By enforcing Trusted Types through CSP, applications can be protected against DOM XSS attacks. Trusted Types ensure that only specifically crafted objects, compliant with established security policies, can be used in dangerous web API calls, thereby securing JavaScript code by default.

```javascript
// Assignment of raw strings is blocked, ensuring safety.
el.innerHTML = 'some string'; // Throws an exception.
const escaped = policy.createHTML('');
el.innerHTML = escaped;  // Results in safe assignment.
```

### analysis: **X-Content-Type-Options**

This header prevents MIME type sniffing, a practice that could lead to XSS vulnerabilities. It ensures that browsers respect the MIME types specified by the server.

**Expected:** X-Content-Type-Options: nosniff

### analysis: **X-Frame-Options**

To combat clickjacking, this header restricts how documents can be embedded in , , , or tags, recommending all documents to specify their embedding permissions explicitly.

**Expected:** X-Frame-Options: DENY

### exploitation: **Cross-Origin Resource Policy (CORP) and Cross-Origin Resource Sharing (CORS)**

CORP is crucial for specifying which resources can be loaded by websites, mitigating cross-site leaks. CORS, on the other hand, allows for a more flexible cross-origin resource sharing mechanism, relaxing the same-origin policy under certain conditions.

**Expected:** Cross-Origin-Resource-Policy: same-origin
Access-Control-Allow-Origin: https://example.com
Access-Control-Allow-Credentials: true

### analysis: **Cross-Origin Embedder Policy (COEP) and Cross-Origin Opener Policy (COOP)**

COEP and COOP are essential for enabling cross-origin isolation, significantly reducing the risk of Spectre-like attacks. They control the loading of cross-origin resources and the interaction with cross-origin windows, respectively.

**Expected:** Cross-Origin-Embedder-Policy: require-corp
Cross-Origin-Opener-Policy: same-origin-allow-popups

### analysis: **HTTP Strict Transport Security (HSTS)**

Lastly, HSTS is a security feature that forces browsers to communicate with servers only over secure HTTPS connections, thereby enhancing privacy and security.

Documented artifact:
Strict-Transport-Security: max-age=3153600

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-web/special-http-headers.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/special-http-headers.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

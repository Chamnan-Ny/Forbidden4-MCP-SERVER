---
id: challenge-server-side-inclusion-edge-side-inclusion-injection-76da64
name: Server Side Inclusion/Edge Side Inclusion Injection
description: (Introduction taken from Apache docs) SSI (Server Side Includes) are directives that are placed in HTML pages, and evaluated on the server while the pages are being served. They let you add dynamically generated content to an existing HTML page, without having to serve the entire page via a CGI program, or other dynamic technology.\ For example, you might place a directive into an existing HTML page, such as: And, when the page is served, this fragment will be evaluated and replaced with its value: Tuesday, 15-Jan-2013 19:28:54 EST The decision of when to use SSI, and when to have your page en
category: web
triggers: [server side inclusion edge side inclusion injection, xss, unknown, server, side, inclusion, edge, injection]
tools: [netcat, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-e226c4770d53
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Server Side Inclusion/Edge Side Inclusion Injection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-e226c4770d53.json` (`TECH-062313C491A13DA6`)
**Source validation:** `imported`

## When to use

- Server Side Inclusion/Edge Side Inclusion Injection
- xss
- Unknown

## Steps

### 1. Server Side Inclusion Basic Information

(Introduction taken from Apache docs) SSI (Server Side Includes) are directives that are placed in HTML pages, and evaluated on the server while the pages are being served. They let you add dynamically generated content to an existing HTML page, without having to serve the entire page via a CGI program, or other dynamic technology.\ For example, you might place a directive into an existing HTML page, such as: And, when the page is served, this fragment will be evaluated and replaced with its val Documented artifact:

**Expected:** shown above.

### 2. ESI Detection

The following header in a response from the server means that the server is using ESI: If you can't find this header, the server might be using ESI anyways.\ A blind exploitation approach can also be used as a request should arrive to the attackers server: Documented artifact: Surrogate-Control: content="ESI/1.0"

### 3. ESI Detection (command 2)

The following header in a response from the server means that the server is using ESI: If you can't find this header, the server might be using ESI anyways.\ A blind exploitation approach can also be used as a request should arrive to the attackers server:

```bash
// Basic detection
hello 
// If previous is reflected as "hello", it's vulnerable

// Blind detection

// XSS Exploitation Example

// Cookie Stealer (bypass httpOnly flag)

// Introduce private local files (Not LFI per se)

// Valid for Akamai, sends debug information in the response
```

### 4. XSS

The following ESI directive will load an arbitrary file inside the response of the server Documented artifact:

### 5. Steal Cookie

Remote steal cookie Steal cookie HTTP\_ONLY with XSS by reflecting it in the response: Documented artifact:

### 6. Steal Cookie (command 2)

Remote steal cookie Steal cookie HTTP\_ONLY with XSS by reflecting it in the response:

```bash
# This will reflect the cookies in the response

# Reflect XSS (you can put '">' URL encoded and the URL encode eveyrhitng to send it in the HTTP request)
')/-->

# It's possible to put more complex JS code to steal cookies or perform actions
```

### 7. Private Local File

Do not confuse this with a "Local File Inclusion": Documented artifact:

### 8. Open Redirect

The following will add a Location header to the response

### 9. Add Header

Add header in forced request Add header in response (useful to bypass "Content-Type: text/json" in a response with XSS) Documented artifact:

### 10. Add Header (command 2)

Add header in forced request Add header in response (useful to bypass "Content-Type: text/json" in a response with XSS)

```bash
'))/-->

# Check the number of url_decode to know how many times you can URL encode the value
```

### 11. Akamai debug

This will send debug information included in the response: Documented artifact:

### 12. ESI + XSLT = XXE

By specifying the xslt value for the _dca_ parameter, it is feasible to include eXtensible Stylesheet Language Transformations (XSLT) based ESI. The inclusion causes the HTTP surrogate to retrieve the XML and XSLT files, with the latter filtering the former. Such XML files are exploitable for _XML External Entity (XXE)_ attacks, enabling attackers to execute SSRF attacks. However, the utility of this approach is limited since ESI includes already serve as an SSRF vector. Due to the absence of su Documented artifact:

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

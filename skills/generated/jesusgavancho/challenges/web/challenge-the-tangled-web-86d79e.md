---
id: challenge-the-tangled-web-86d79e
name: The Tangled Web
description: Case-insensitive IANA's list of valid scheme names such as: http: and ftp: Common browsers and third-party apps have their own. Pseudo-urls such as: data: and javascript: Distinguishing between fully qualified absolute and relative urls: In a compliant absolute URL, only +,-,. may appear before : However in practice, they ignore leading newlines and white-spaces. Internet Explorer ignores the entire nonprintable character range of ASCII codes 0x01 to 0x1F. Chrome additionally skips 0x00, the NUL character. Most implementations also ignore newlines and tabs in the middle of scheme names.
category: web
triggers: [the tangled web, path_traversal, unknown, tangled, web]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-obsidian-f8e27cd42480
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# The Tangled Web

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-f8e27cd42480.json` (`TECH-8FEB0969F185D91B`)
**Source validation:** `imported`

## When to use

- The Tangled Web
- path_traversal
- Unknown

## Steps

### 1. Server Address

Case-insensitive DNS name (such as example.com) Raw IPv4 address (such as 127.0.0.1) IPv6 address in square brackets (such as [0:0:0:0:0:0:0:1]) IP notations relaxation: http://127.0.0.1/ http://0x7f.1/ http://017700000001/ DNS names: Theoretically, DNS labels need to conform to a very narrow character set (specifically, alpha- numerics, “.”, and “-”, as defined in RFC 1035) Documented artifact: One fascinating behavior of the URL parsers in all of the mainstream browsers is their willingness to treat the character “o” (ideographic full stop, Unicode point U+3002) identically to a period in hostnames but not anywhere else in the URL. This is report- edly because certain Chinese keyboard mappings make it much easier to type this symbol than the expected 7-bit ASCII value.

### 2. Handling of Non-US-ASCII Text

UTF-8 required more bytes to encode high-bit characters. Servers would not be able to tell if that %B1 was supposed to mean “±”, “a”, or some other character specific to the user’s native script. Most browsers internally transcode URL path segments to UTF-8. The traditional percent-encoding approach left just one URL segment. The well-established DNS standard permitted only period-delimited alphanumerics and dashes to appear in domain names Therefore IDNA introduced punycode (which was problemat Documented artifact: Intent: http://www.r ę czniki.pl/r ę cznik?model=Ja ś #Złóż_zamówienie Actual URL: http://www.xn--rczniki-98a.pl/r%C4%99cznik?model=Ja%B6 #Złóż_zamówienie

### 3. Common URL Schemes and Their Function

Browser-supported, document-fetching: http, https, ftp, file, gopher, shttp Third-party and plugins: mailto, firefoxurl, cf Nonencapsulating pseudo-protocols: javascript, data Documented artifact: data:text/plain,Why,%20hello%20there! data:text/html,alert(document.location)

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

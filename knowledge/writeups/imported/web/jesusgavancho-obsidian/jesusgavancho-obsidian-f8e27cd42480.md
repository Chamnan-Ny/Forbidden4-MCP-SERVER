# The Tangled Web

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8FEB0969F185D91B`
> Repository: jesusgavancho/obsidian
> Original path: books/tangled.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/books/tangled.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Case-insensitive IANA's list of valid scheme names such as: http: and ftp: Common browsers and third-party apps have their own. Pseudo-urls such as: data: and javascript: Distinguishing between fully qualified absolute and relative urls: In a compliant absolute URL, only +,-,. may appear before : However in practice, they ignore leading newlines and white-spaces. Internet Explorer ignores the entire nonprintable character range of ASCII codes 0x01 to 0x1F. Chrome additionally skips 0x00, the NUL character. Most implementations also ignore newlines and tabs in the middle of scheme names.

## Concept

Case-insensitive IANA's list of valid scheme names such as: http: and ftp: Common browsers and third-party apps have their own. Pseudo-urls such as: data: and javascript: Distinguishing between fully qualified absolute and relative urls: In a compliant absolute URL, only +,-,. may appear before : However in practice, they ignore leading newlines and white-spaces. Internet Explorer ignores the entire nonprintable character range of ASCII codes 0x01 to 0x1F. Chrome additionally skips 0x00, the NUL character. Most implementations also ignore newlines and tabs in the middle of scheme names.

## Objective

Reproduce the documented solution for The Tangled Web and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Server Address
- Handling of Non-US-ASCII Text
- Common URL Schemes and Their Function

## Tools

file

## Phases

### analysis: Server Address

Case-insensitive DNS name (such as example.com) Raw IPv4 address (such as 127.0.0.1) IPv6 address in square brackets (such as [0:0:0:0:0:0:0:1]) IP notations relaxation: http://127.0.0.1/ http://0x7f.1/ http://017700000001/ DNS names: Theoretically, DNS labels need to conform to a very narrow character set (specifically, alpha- numerics, “.”, and “-”, as defined in RFC 1035)

Documented artifact:
One fascinating behavior of the URL parsers in all of the mainstream
browsers is their willingness to treat the character “o” (ideographic full
stop, Unicode point U+3002) identically to a period in hostnames but not
anywhere else in the URL. This is report- edly because certain Chinese
keyboard mappings make it much easier to type this symbol than the expected
7-bit ASCII value.

### analysis: Handling of Non-US-ASCII Text

UTF-8 required more bytes to encode high-bit characters. Servers would not be able to tell if that %B1 was supposed to mean “±”, “a”, or some other character specific to the user’s native script. Most browsers internally transcode URL path segments to UTF-8. The traditional percent-encoding approach left just one URL segment. The well-established DNS standard permitted only period-delimited alphanumerics and dashes to appear in domain names Therefore IDNA introduced punycode (which was problemat

Documented artifact:
Intent: http://www.r ę czniki.pl/r ę cznik?model=Ja ś #Złóż_zamówienie
Actual URL: http://www.xn--rczniki-98a.pl/r%C4%99cznik?model=Ja%B6 #Złóż_zamówienie

### analysis: Common URL Schemes and Their Function

Browser-supported, document-fetching: http, https, ftp, file, gopher, shttp Third-party and plugins: mailto, firefoxurl, cf Nonencapsulating pseudo-protocols: javascript, data

Documented artifact:
data:text/plain,Why,%20hello%20there!
data:text/html,alert(document.location)

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `books/tangled.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/books/tangled.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

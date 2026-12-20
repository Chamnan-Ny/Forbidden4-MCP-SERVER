# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43507099A7C55786`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/xss-cross-site-scripting/server-side-xss-dynamic-pdf.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xss-cross-site-scripting/server-side-xss-dynamic-pdf.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

If a web page is creating a PDF using user controlled input, you can try to trick the bot that is creating the PDF into executing arbitrary JS code.\ So, if the PDF creator bot finds some kind of HTML tags, it is going to interpret them, and you can abuse this behaviour to cause a Server XSS. Please, notice that the tags don't work always, so you will need a different method to execute JS (for example, abusing Basic blind discovery, load a resource If the bot is accessing a file:// path, you will discover the internal path if not, you will at least have wich path the bot is accessing ')"/>

## Concept

If a web page is creating a PDF using user controlled input, you can try to trick the bot that is creating the PDF into executing arbitrary JS code.\ So, if the PDF creator bot finds some kind of HTML tags, it is going to interpret them, and you can abuse this behaviour to cause a Server XSS. Please, notice that the tags don't work always, so you will need a different method to execute JS (for example, abusing Basic blind discovery, load a resource If the bot is accessing a file:// path, you will discover the internal path if not, you will at least have wich path the bot is accessing ')"/>

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Server Side XSS (Dynamic PDF)
- Server Side XSS (Dynamic PDF) (command 2)

## Tools

file

## Phases

### analysis: Server Side XSS (Dynamic PDF)

If a web page is creating a PDF using user controlled input, you can try to trick the bot that is creating the PDF into executing arbitrary JS code.\ So, if the PDF creator bot finds some kind of HTML tags, it is going to interpret them, and you can abuse this behaviour to cause a Server XSS. Please, notice that the tags don't work always, so you will need a different method to execute JS (for example, abusing Basic blind discovery, load a resource If the bot is accessing a file:// path, you wil

**Expected:** ### SVG

Any of the previous of following payloads may be used inside this SVG payload. One iframe accessing Burpcollab subdomain and another one accessing the metadata endpoint are put as examples.
...
You can find a lot **other SVG payloads** in [**https://github.com/allanlw/svg-cheatsheet**](https://github.com/allanlw/svg-cheatsheet)

### Path disclosure
...
### Load an external script

The best conformable way to exploit this vulnerability is to abuse the vulnerability to make the bot load a script you control locally. Then, you will be able to change the payload locally and make the bot load it with the same code every time.
...
### Read local file / SSRF

{% hint style="warning" %}
Change `file:///etc/passwd` for `http://{target_ip}/latest/user-data` for example to **try to access an external web page (SSRF)**.

If SSRF is allowed, but you **cannot reach** an interesting domain or IP, [check this page for potential bypasses](../ssrf-server-side-request-forgery/url-format-bypass.md).
{% endhint %}

### analysis: Server Side XSS (Dynamic PDF) (command 2)

If a web page is creating a PDF using user controlled input, you can try to trick the bot that is creating the PDF into executing arbitrary JS code.\ So, if the PDF creator bot finds some kind of HTML tags, it is going to interpret them, and you can abuse this behaviour to cause a Server XSS. Please, notice that the tags don't work always, so you will need a different method to execute JS (for example, abusing Basic blind discovery, load a resource If the bot is accessing a file:// path, you wil

**Expected:** ### SVG

Any of the previous of following payloads may be used inside this SVG payload. One iframe accessing Burpcollab subdomain and another one accessing the metadata endpoint are put as examples.
...
You can find a lot **other SVG payloads** in [**https://github.com/allanlw/svg-cheatsheet**](https://github.com/allanlw/svg-cheatsheet)

### Path disclosure
...
### Load an external script

The best conformable way to exploit this vulnerability is to abuse the vulnerability to make the bot load a script you control locally. Then, you will be able to change the payload locally and make the bot load it with the same code every time.
...
### Read local file / SSRF

{% hint style="warning" %}
Change `file:///etc/passwd` for `http://{target_ip}/latest/user-data` for example to **try to access an external web page (SSRF)**.

If SSRF is allowed, but you **cannot reach** an interesting domain or IP, [check this page for potential bypasses](../ssrf-server-side-request-forgery/url-format-bypass.md).
{% endhint %}

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/xss-cross-site-scripting/server-side-xss-dynamic-pdf.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xss-cross-site-scripting/server-side-xss-dynamic-pdf.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-952C14B6480231DC`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF_redpwn/notepad.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF_redpwn/notepad.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

This note-taking site seems a bit off. The application sources were attached: app.py: Dockerfile: templates/index.html: templates/errors/bad_content.html: templates/errors/long_content.html:

## Concept

This note-taking site seems a bit off. The application sources were attached: app.py: Dockerfile: templates/index.html: templates/errors/bad_content.html: templates/errors/long_content.html:

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python, file

## Phases

### exploitation: Solution

We visit the website and get a note-taking application. After posting a note, the note contents get saved to a file on the server and we can visit it and view the note. For example, if we post test, we are redirected to a URL such as https://notepad.mars.picoctf.net/static/test-gDpEQjbSwSQ.html which contains our note: test. The URL is composed of the first 128 characters of our note, concatenated to a hyphen and then a random string. The file is saved as an HTML file in the static folder. Revie

```python
f"static/{url_fix(content[:128])}-{token_urlsafe(8)}.html"
```

**Expected:** {% if error is not none %}

### error: {{ error }}

{% include "errors/" + error + ".html" ignore missing %}
{% endif %}
...
..\templates\errors\aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabcdefg
This is a test
...
(Cmd) send test
test

### exploitation: Solution (command 2)

We visit the website and get a note-taking application. After posting a note, the note contents get saved to a file on the server and we can visit it and view the note. For example, if we post test, we are redirected to a URL such as https://notepad.mars.picoctf.net/static/test-gDpEQjbSwSQ.html which contains our note: test. The URL is composed of the first 128 characters of our note, concatenated to a hyphen and then a random string. The file is saved as an HTML file in the static folder. Revie

```python
if "_" in content or "/" in content:
 return redirect(url_for("index", error="bad_content"))
```

**Expected:** {% if error is not none %}

### error: {{ error }}

{% include "errors/" + error + ".html" ignore missing %}
{% endif %}
...
..\templates\errors\aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabcdefg
This is a test
...
(Cmd) send test
test

### exploitation: Solution (command 3)

We visit the website and get a note-taking application. After posting a note, the note contents get saved to a file on the server and we can visit it and view the note. For example, if we post test, we are redirected to a URL such as https://notepad.mars.picoctf.net/static/test-gDpEQjbSwSQ.html which contains our note: test. The URL is composed of the first 128 characters of our note, concatenated to a hyphen and then a random string. The file is saved as an HTML file in the static folder. Revie

```python
def url_fix(s: str, charset: str = "utf-8") -> str:
 r"""Sometimes you get an URL by a user that just isn't a real URL because
 it contains unsafe characters like ' ' and so on. This function can fix
 some of the problems in a similar way browsers handle data entered by the
 user:
 >>> url_fix('http://de.wikipedia.org/wiki/Elf (Begriffskl\xe4rung)')
 'http://de.wikipedia.org/wiki/Elf%20(Begriffskl%C3%A4rung)'
 :param s: the string with the URL to fix.
 :param charset: The target charset for the URL if the url was given
 as a string.
 """
 # First step is to switch to text processing and to convert
 # backslashes (which are invalid in URLs anyways) to slashes. This is
 # consistent with what Chrome does.
 s = _to_str(s, charset, "replace").replace("\\", "/")

 # For the specific case that we look like a malformed windows URL
 # we want to fix this up manually:
 if s.startswith("file://") and s[7:8].isalpha() and s[8:10] in (":/", "|/"):
 s = f"file:///{s[7:]}"

 url = url_parse(s)
 path = url_quote(url.path, charset, safe="/%+$!*'(),")
 qs = url_quote_plus(url.query, charset, safe=":&%=+$!*'(),")
 anchor = url_quote_plus(url.fragment, charset, safe=":&%=+$!*'(),")
 return url_unparse((url.scheme, url.encode_netloc(), path, qs, anchor))
```

**Expected:** {% if error is not none %}

### error: {{ error }}

{% include "errors/" + error + ".html" ignore missing %}
{% endif %}
...
..\templates\errors\aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabcdefg
This is a test
...
(Cmd) send test
test

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF_redpwn/notepad.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF_redpwn/notepad.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

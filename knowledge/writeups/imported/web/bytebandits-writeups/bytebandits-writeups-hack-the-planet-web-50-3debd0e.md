# hack-the-planet (web-50)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE7B6904C33C027B`
> Repository: ByteBandits/writeups
> Original path: hackover-ctf-2015/web/hack-the-planet/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/hackover-ctf-2015/web/hack-the-planet/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Hackover CTF 2015
**Difficulty:** 

## Description

Public hackover ctf 2015 write-up for hack-the-planet (web-50).

## Concept

Reproduce the documented solution for hack-the-planet (web-50) and recover the flag.

## Objective

Reproduce the documented solution for hack-the-planet (web-50) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

burpsuite

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Hacking a site is basic task for any skilled hacker.
Methods range from brute force to talking to people.
No matter which method you choose, don't forget to use head.

HINT: His question is the answer 
http://hack-the-planet.hackover.h4q.it

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```go
package main

const (
	flagPW = "XXX"
	flag   = "hackover15{XXX}"
)

func login(w http.ResponseWriter, r *http.Request) {
	switch r.Method {
	case "HEAD":
		hint(w, r)
	case "POST":
		check(w, r)
	default:
		gotoFail(w, r, "/fail.jpg", http.StatusMethodNotAllowed)
	}
}

func hint(w http.ResponseWriter, r *http.Request) {
	if r.Header.Get("X-XXX") == "XXX" {
		w.Header().Set("X-XXX", flagPW)
		w.WriteHeader(http.StatusAccepted)
		return
	}
	w.Header().Set("X-XXX", "XXX")
	w.WriteHeader(http.StatusPartialContent)
}

func check(w http.ResponseWriter, r *http.Request) {
	if err := r.ParseForm(); err != nil {
		gotoFail(w, r, "fail.jpg", 401)
	}
	if r.PostForm.Get("pw") != flagPW {
		gotoFail(w, r, "fail.jpg", 401)
	}

	w.WriteHeader(http.StatusAccepted)
	if _, err := w.Write([]byte(flag)); err != nil {
	}
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Kate Libby: You wish! You'll do shitwork, scan, crack copyrights...
Dade Murphy: And if I win?
Kate Libby: Make it my first-born!
Dade Murphy: Make it our first-date!
Kate Libby: I don't DO dates. But I don't lose either, so you're on!

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** "X-Hackers-Dade-Murphy": "And if I win?"

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** "X-Hackers-The-Five-Most-Used-Passwords-Are": "password,secret,love,god,sex"

## Source

- Repository: `ByteBandits/writeups`
- Path: `hackover-ctf-2015/web/hack-the-planet/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/hackover-ctf-2015/web/hack-the-planet/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

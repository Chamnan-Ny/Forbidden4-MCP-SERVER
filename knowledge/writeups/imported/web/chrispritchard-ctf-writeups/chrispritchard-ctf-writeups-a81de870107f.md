# Go Scripting guide - Making web requests

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2F4388DAA1DCCD1D`
> Repository: ChrisPritchard/ctf-writeups
> Original path: GO-SCRIPTING.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/GO-SCRIPTING.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

set the imports (not all are needed based on scenario) and create a client: set to the burp proxy: disable 302 following: make a get request: make a post/put/etc request with a string body (and cookies): make a request with a json body: sending a file in a multipart form: reading response headers: reading the response body:

## Concept

set the imports (not all are needed based on scenario) and create a client: set to the burp proxy: disable 302 following: make a get request: make a post/put/etc request with a string body (and cookies): make a request with a json body: sending a file in a multipart form: reading response headers: reading the response body:

## Objective

Apply the documented Making web requests technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Making web requests
- Making web requests (command 2)
- Making web requests (command 3)
- set the imports (not all are needed based on scenario) and create a client:

## Tools

burpsuite, python, strings, file

## Phases

### analysis: Recognize Making web requests

set the imports (not all are needed based on scenario) and create a client:

### exploitation: Making web requests

Apply the documented making web requests technique with challenge-specific parameters and inspect the result.

```go
import (
	"fmt"
	"io/ioutil"
	"log"
	"net/http"
	"net/url"
	"os"
	"strings"
)

var client = &http.Client{}
```

### analysis: Making web requests (implementation 2)

Apply the documented making web requests technique with challenge-specific parameters and inspect the result.

```go
proxyUrl, _ := url.Parse("http://127.0.0.1:8080")
client.Transport = &http.<REDACTED_FLAG>
```

### analysis: Making web requests (implementation 3)

Apply the documented making web requests technique with challenge-specific parameters and inspect the result.

```go
client.CheckRedirect = func(req *http.Request, via []*http.Request) error {
    return http.ErrUseLastResponse
}
```

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `GO-SCRIPTING.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/GO-SCRIPTING.md
- Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/GO-SCRIPTING.md#making-web-requests

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

---
id: challenge-go-scripting-guide-making-web-requests-393c98
name: Go Scripting guide - Making web requests
description: set the imports (not all are needed based on scenario) and create a client: set to the burp proxy: disable 302 following: make a get request: make a post/put/etc request with a string body (and cookies): make a request with a json body: sending a file in a multipart form: reading response headers: reading the response body:
category: web
triggers: [go scripting guide, xss, unknown, scripting, guide, making, web, requests]
tools: [burpsuite, python, strings, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: chrispritchard-ctf-writeups-a81de870107f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Go Scripting guide - Making web requests

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-a81de870107f.json` (`TECH-2F4388DAA1DCCD1D`)
**Source validation:** `imported`

## When to use

- Go Scripting guide
- xss
- Unknown

## Steps

### 1. Recognize Making web requests

set the imports (not all are needed based on scenario) and create a client:

### 2. Making web requests

Apply the documented making web requests technique with challenge-specific parameters and inspect the result.

```bash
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

### 3. Making web requests (implementation 2)

Apply the documented making web requests technique with challenge-specific parameters and inspect the result.

```bash
proxyUrl, _ := url.Parse("http://127.0.0.1:8080")
client.Transport = &http.<REDACTED_FLAG>
```

### 4. Making web requests (implementation 3)

Apply the documented making web requests technique with challenge-specific parameters and inspect the result.

```bash
client.CheckRedirect = func(req *http.Request, via []*http.Request) error {
    return http.ErrUseLastResponse
}
```

## Placeholders to review

`REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

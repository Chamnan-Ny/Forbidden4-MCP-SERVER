# wiki

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3E0B2F5EA03FE602`
> Repository: WheeledCord/DownUnderCTF-2025-Writeup
> Original path: wiki/WRITEUP.md
> Source: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/wiki/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

wiki ==== gemini wiki crawling challenge, continuation of horoscopes challenge says "Use the Wiki to find the flag..." and mentions it's a horoscopes continuation. so we already know how to connect to gemini servers from that challenge. tried connecting to the gemini server on the default port 1965: but gemini protocol needs proper requests. tried a few different approaches but realized this is basically a web crawling problem - need to spider through all the wiki pages to find where the flag is hidden. wrote a quick go script to crawl through all the gemini links: the crawler starts at gemini://localhost:1965 and recursively follows all the => link directives in gemini format. it searches each page for "DUCTF" and keeps track of which pages it's already visited. after running the crawler it finds the flag hidden somewhere in the wiki content. flag: <REDACTED_FLAG>

## Concept

wiki ==== gemini wiki crawling challenge, continuation of horoscopes challenge says "Use the Wiki to find the flag..." and mentions it's a horoscopes continuation. so we already know how to connect to gemini servers from that challenge. tried connecting to the gemini server on the default port 1965: but gemini protocol needs proper requests. tried a few different approaches but realized this is basically a web crawling problem - need to spider through all the wiki pages to find where the flag is hidden. wrote a quick go script to crawl through all the gemini links: the crawler starts at gemini://localhost:1965 and recursively follows all the => link directives in gemini format. it searches each page for "DUCTF" and keeps track of which pages it's already visited. after running the crawler it finds the flag hidden somewhere in the wiki content. flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for wiki and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

netcat, strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
nc localhost 1965
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```go
package main

import (
    "fmt"
    "io"
    "net/url"
    "strings"
    "sync"
    "github.com/makeworld-the-better-one/go-gemini"
)

func main() {
    client := &gemini.Client{}
    startURL := "gemini://localhost:1965"
    
    // crawl recursively through all gemini links
    // look for "DUCTF" in page content
    // follow => link directives
}
```

## Source

- Repository: `WheeledCord/DownUnderCTF-2025-Writeup`
- Path: `wiki/WRITEUP.md`
- Commit: `0b5d25fadda7a8e17ec3c153c3a66d22c721fab7`
- URL: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/wiki/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

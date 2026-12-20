# Session

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FB1A4F5D2B84FC12`
> Repository: NeSE-Team/OurChallenges
> Original path: XNUCA2019Final/awd1_with_exp/go/source/middleware/session/README.md
> Source: https://github.com/NeSE-Team/OurChallenges/blob/c7c2c3b5e377fc9f9c9ac5dfefa72630d6b4307f/XNUCA2019Final/awd1_with_exp/go/source/middleware/session/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** XNUCA 2019 Final
**Difficulty:** 

## Description

Public xnuca 2019 final write-up for Session.

## Concept

Public xnuca 2019 final write-up for Session.

## Objective

Reproduce the documented solution for Session and recover the flag.

## Prerequisites

- Install: go get github.com/hobo-go/echo-mw/session

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Installation
- Usage

## Phases

### analysis: Installation

Perform the documented Installation step.

```bash
go get github.com/hobo-go/echo-mw/session
```

### analysis: Usage

Perform the documented Usage step.

```go
package main

import (
    "net/http"

    "github.com/gorilla/context"
    "github.com/labstack/echo"
    "github.com/hobo-go/echo-mw/session"
)

func index(c *echo.Context) error {
    session := session.Default(c)

    var count int
    v := session.Get("count")

    if v == nil {
        count = 0
    } else {
        count = v.(int)
        count += 1
    }

    session.Set("count", count)
    session.Save()

    data := struct {
        Visit int
    }{
        Visit: count,
    }

    return c.JSON(http.StatusOK, data)
}

func main() {
    store := session.NewCookieStore([]byte("secret-key"))
    // store := session.NewFilesystemStore("", []byte("secret-key"))
    // store, err := session.NewRedisStore(32, "tcp", "localhost:6379", "", []byte("secret-key"))
    // if err != nil {
    //     panic(err)
    // }

    e := echo.New()

    // Attach middleware
    e.Use(session.Sessions("ESESSION", store))

    // Routes
    e.Get("/", index)

    // Wrap echo with a context.ClearHandler
    http.ListenAndServe(":8080", context.ClearHandler(e))
}
```

## Source

- Repository: `NeSE-Team/OurChallenges`
- Path: `XNUCA2019Final/awd1_with_exp/go/source/middleware/session/README.md`
- Commit: `c7c2c3b5e377fc9f9c9ac5dfefa72630d6b4307f`
- URL: https://github.com/NeSE-Team/OurChallenges/blob/c7c2c3b5e377fc9f9c9ac5dfefa72630d6b4307f/XNUCA2019Final/awd1_with_exp/go/source/middleware/session/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

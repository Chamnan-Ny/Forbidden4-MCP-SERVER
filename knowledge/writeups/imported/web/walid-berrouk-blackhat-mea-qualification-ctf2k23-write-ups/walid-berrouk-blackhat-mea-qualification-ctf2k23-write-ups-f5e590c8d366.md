# Authy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-345CF9CAC2481AE2`
> Repository: Walid-Berrouk/BlackHat_MEA_Qualification_CTF2k23_Write-Ups
> Original path: web/authy/solution.md
> Source: https://github.com/Walid-Berrouk/BlackHat_MEA_Qualification_CTF2k23_Write-Ups/blob/30939f15c5ad68c69fca03ce32ae7dab802e4c5b/web/authy/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

I have just learned Golang and trying to build a small authentication platform with it. It's a simple API so it should be secure right ?

## Concept

I have just learned Golang and trying to build a small authentication platform with it. It's a simple API so it should be secure right ?

## Objective

Reproduce the documented solution for Authy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-Up
- Write-Up (command 2)
- Write-Up (command 3)

## Tools

curl

## Phases

### analysis: Write-Up

In /registration In /login More precisaly []rune: []rune is a slice of runes. Runes in Go represent Unicode code points, which can be used to work with characters from various languages and symbol sets. Converting a string to a slice of runes allows you to access and manipulate individual characters more easily, especially in cases where multi-byte characters are involved. String to Runes Conversion: go str := "Hello, 世界" // A string containing both ASCII and non-ASCII characters runes := []rune

```go
if len(user.Password) < 6 {
     log.Error("Password too short")
     resp := c.JSON(http.StatusConflict, helper.ErrorLog(http.StatusConflict, "Password too short", "EXT_REF"))
     return resp
}
```

**Expected:** {"username":"rivenche","firstname":"walid","lastname":"bembem","password":"$2a$05$JnHtLiI9fDx892T/.7G0N.mSYBFxOMXsj6LtShdlPeYh43wtZW.dq","token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJmaXJzdG5hbWUiOiJ3YWxpZCIsImxhc3RuYW1lIjoiYmVtYmVtIiwidXNlcm5hbWUiOiJyaXZlbmNoZSJ9.B2u2LZo3AgRfUDYz2lj27B1bMJh3nTuLeJnjlRca4NQ","date_created":"2023-10-08 16:19:13"}
...
{"flag":"<REDACTED_FLAG>"}

### analysis: Write-Up (command 2)

In /registration In /login More precisaly []rune: []rune is a slice of runes. Runes in Go represent Unicode code points, which can be used to work with characters from various languages and symbol sets. Converting a string to a slice of runes allows you to access and manipulate individual characters more easily, especially in cases where multi-byte characters are involved. String to Runes Conversion: go str := "Hello, 世界" // A string containing both ASCII and non-ASCII characters runes := []rune

```go
password := []rune(user.Password)
result.Token = <REDACTED_SECRET>, result.Firstname, result.Lastname, os.Getenv("SECRET"))
if len(password) < 6 {
     flag := os.Getenv("FLAG")
     res := &<REDACTED_FLAG>
     resp := c.JSON(http.StatusOK, res)
     log.Info()
     return resp
}
```

**Expected:** {"username":"rivenche","firstname":"walid","lastname":"bembem","password":"$2a$05$JnHtLiI9fDx892T/.7G0N.mSYBFxOMXsj6LtShdlPeYh43wtZW.dq","token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJmaXJzdG5hbWUiOiJ3YWxpZCIsImxhc3RuYW1lIjoiYmVtYmVtIiwidXNlcm5hbWUiOiJyaXZlbmNoZSJ9.B2u2LZo3AgRfUDYz2lj27B1bMJh3nTuLeJnjlRca4NQ","date_created":"2023-10-08 16:19:13"}
...
{"flag":"<REDACTED_FLAG>"}

### analysis: Write-Up (command 3)

In /registration In /login More precisaly []rune: []rune is a slice of runes. Runes in Go represent Unicode code points, which can be used to work with characters from various languages and symbol sets. Converting a string to a slice of runes allows you to access and manipulate individual characters more easily, especially in cases where multi-byte characters are involved. String to Runes Conversion: go str := "Hello, 世界" // A string containing both ASCII and non-ASCII characters runes := []rune

```go
password := []rune(user.Password)
```

**Expected:** {"username":"rivenche","firstname":"walid","lastname":"bembem","password":"$2a$05$JnHtLiI9fDx892T/.7G0N.mSYBFxOMXsj6LtShdlPeYh43wtZW.dq","token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJmaXJzdG5hbWUiOiJ3YWxpZCIsImxhc3RuYW1lIjoiYmVtYmVtIiwidXNlcm5hbWUiOiJyaXZlbmNoZSJ9.B2u2LZo3AgRfUDYz2lj27B1bMJh3nTuLeJnjlRca4NQ","date_created":"2023-10-08 16:19:13"}
...
{"flag":"<REDACTED_FLAG>"}

## Source

- Repository: `Walid-Berrouk/BlackHat_MEA_Qualification_CTF2k23_Write-Ups`
- Path: `web/authy/solution.md`
- Commit: `30939f15c5ad68c69fca03ce32ae7dab802e4c5b`
- URL: https://github.com/Walid-Berrouk/BlackHat_MEA_Qualification_CTF2k23_Write-Ups/blob/30939f15c5ad68c69fca03ce32ae7dab802e4c5b/web/authy/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

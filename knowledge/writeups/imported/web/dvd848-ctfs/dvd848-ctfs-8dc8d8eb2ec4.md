# Big in Japan

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7251B31AAB2F2469`
> Repository: Dvd848/CTFs
> Original path: 2025_AppSec-IL/Big-in-Japan.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_AppSec-IL/Big-in-Japan.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** 2025 AppSec IL
**Difficulty:** 

## Description

皆さんこんにちは！ ボット様はURLが必要！急いで作っていきましょう！ 神聖なURLは稲荷神社の賢いキツネに捧げられます

## Concept

皆さんこんにちは！ ボット様はURLが必要！急いで作っていきましょう！ 神聖なURLは稲荷神社の賢いキツネに捧げられます

## Objective

Reproduce the documented solution for Big in Japan and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python

## Phases

### exploitation: Solution

For this challenge, we got a simple website with a submission for labeled "Enter your URL here". If we try to enter just any URL, we get an error: "Please provide a valid URL from the big-in-japan.appsecil.ctf.today domain". When we follow the instructions, we get a different message: "Success: The URL was clicked successfully". So, we can enter any URL (as long as it belongs to our subdomain, at least supposedly) and some bot in the background will click it. This usually means that we need to f

Documented artifact:

    const filteredURLFromBackend = "";
    const urlFromFrontend = new URLSearchParams(location.search).get("url");
    if (urlFromFrontend && filteredURLFromBackend) {
        setTimeout(function () {
            location.href = filteredURLFromBackend;
        }, 1000);
    }

### exploitation: Solution (command 2)

For this challenge, we got a simple website with a submission for labeled "Enter your URL here". If we try to enter just any URL, we get an error: "Please provide a valid URL from the big-in-japan.appsecil.ctf.today domain". When we follow the instructions, we get a different message: "Success: The URL was clicked successfully". So, we can enter any URL (as long as it belongs to our subdomain, at least supposedly) and some bot in the background will click it. This usually means that we need to f

Documented artifact:
https://big-in-japan.appsecil.ctf.today/?url=https://jctf1.free.beeceptor.com/

### exploitation: Solution (command 3)

For this challenge, we got a simple website with a submission for labeled "Enter your URL here". If we try to enter just any URL, we get an error: "Please provide a valid URL from the big-in-japan.appsecil.ctf.today domain". When we follow the instructions, we get a different message: "Success: The URL was clicked successfully". So, we can enter any URL (as long as it belongs to our subdomain, at least supposedly) and some bot in the background will click it. This usually means that we need to f

Documented artifact:

    const filteredURLFromBackend = "https://jctf1.free.beeceptor.com/";
    const urlFromFrontend = new URLSearchParams(location.search).get("url");
    if (urlFromFrontend && filteredURLFromBackend) {
        setTimeout(function () {
            location.href = filteredURLFromBackend;
        }, 1000);
    }

## Source

- Repository: `Dvd848/CTFs`
- Path: `2025_AppSec-IL/Big-in-Japan.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_AppSec-IL/Big-in-Japan.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

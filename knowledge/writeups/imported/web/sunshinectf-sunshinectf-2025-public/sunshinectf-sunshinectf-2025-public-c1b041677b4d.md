# Lunar Code Invasion 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1396FFE02882F444`
> Repository: SunshineCTF/SunshineCTF-2025-Public
> Original path: Web/Lunar_Auth/writeup.md
> Source: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/Web/Lunar_Auth/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SunshineCTF 2025 Public
**Difficulty:** 

## Description

Public sunshinectf 2025 public write-up for Lunar Code Invasion 2025.

## Concept

Public sunshinectf 2025 public write-up for Lunar Code Invasion 2025.

## Objective

Reproduce the documented solution for Lunar Code Invasion 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** # tired of these annoying search engine bots scraping the admin panel page logins:

Disallow: /admin

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** [TRUNCATED]
    /*
    To reduce load on our servers from the recent space DDOS-ers we have lowered login attempts by using Base64 encoded encryption
    ("encryption" 💀) on the client side.
    
    TODO: implement proper encryption.
    */
    const real_username = atob("YWxpbXVoYW1tYWRzZWN1cmVk");
    const real_passwd   = atob("UzNjdXI0X1BAJCR3MFJEIQ==");

    document.addEventListener("DOMContentLoaded", () => {
        const form = document.querySelector("form");
[TRUNCATED]

## Source

- Repository: `SunshineCTF/SunshineCTF-2025-Public`
- Path: `Web/Lunar_Auth/writeup.md`
- Commit: `2298771a7313a38d5bfbdca94f558b75b9eaf1ac`
- URL: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/Web/Lunar_Auth/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

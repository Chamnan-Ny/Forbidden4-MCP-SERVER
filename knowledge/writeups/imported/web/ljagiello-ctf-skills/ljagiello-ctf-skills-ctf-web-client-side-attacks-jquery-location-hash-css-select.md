# CTF Web - Client-Side Attacks - jQuery $(location.hash) CSS Selector Timing Leak (hxp 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA50E606FFCD7FF0`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/client-side.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side.md#jquery-locationhash-css-selector-timing-leak-hxp-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Target page calls $(location.hash).addClass(...). Passing a URL fragment that parses as a CSS selector causes jQuery to invoke Sizzle, which walks the DOM matching the selector. Stacking deeply nested :has() pseudo-classes blows up selector evaluation time predictably (~2 s) only when the selector *matches*, creating a Boolean timing oracle on any attribute the bot's DOM exposes (for example body[data-user-id^='1']).

## Concept

Apply the documented jQuery $(location.hash) CSS Selector Timing Leak (hxp 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented jQuery $(location.hash) CSS Selector Timing Leak (hxp 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- Target page calls $(location.hash).addClass(...). Passing a URL fragment that parses as a CSS selector causes jQuery to invoke Sizzle, which walks the DOM matching the selector. St
- jQuery $(location.hash) CSS Selector Timing Leak (hxp 2018)

## Phases

### analysis: Recognize jQuery $(location.hash) CSS Selector Timing Leak (hxp 2018)

Target page calls $(location.hash).addClass(...). Passing a URL fragment that parses as a CSS selector causes jQuery to invoke Sizzle, which walks the DOM matching the selector. Stacking deeply nested :has() pseudo-classes blows up selector evaluation time predictably (~2 s) only when the selector *matches*, creating a Boolean timing oracle on any attribute the bot's DOM exposes (for example body[data-user-id^='1']).

### exploitation: jQuery $(location.hash) CSS Selector Timing Leak (hxp 2018)

Apply the documented jquery $(location.hash) css selector timing leak (hxp 2018) technique with challenge-specific parameters and inspect the result.

**Expected:** http://127.0.0.1/?id=...#*:has(*:has(*:has(*:has(*:has(body[data-user-id^='1'])))))

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/client-side.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side.md#jquery-locationhash-css-selector-timing-leak-hxp-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

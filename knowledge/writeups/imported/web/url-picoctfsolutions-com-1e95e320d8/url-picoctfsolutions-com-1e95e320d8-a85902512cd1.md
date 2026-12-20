# North-South picoCTF 2026 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FB39C405517728C6`
> Repository: url/picoctfsolutions-com-1e95e320d8
> Original path: https://picoctfsolutions.com/picoctf-2026-north-south
> Source: https://picoctfsolutions.com/picoctf-2026-north-south
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

I've set up geo-based routing - can you outsmart it? Access to the real service is restricted based on your geographic location. Only requests from a specific region are routed to the server that holds the flag. Setup Launch the challenge instance and note the URL. Get a VPN service with an Iceland server (e.g. ProtonVPN, Mullvad, or a browser extension like Browsec that lets you pick a country). Connect to an Iceland exit before proceeding.

## Concept

I've set up geo-based routing - can you outsmart it? Access to the real service is restricted based on your geographic location. Only requests from a specific region are routed to the server that holds the flag. Setup Launch the challenge instance and note the URL. Get a VPN service with an Iceland server (e.g. ProtonVPN, Mullvad, or a browser extension like Browsec that lets you pick a country). Connect to an Iceland exit before proceeding.

## Objective

Reproduce the documented solution for North-South picoCTF 2026 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

curl, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Geo-restriction: read the config and bypass with a VPNObservationThe description mentions geo-based routing, and the linked Nginx config routes to the flag server only when the GeoIP country code is IS. Come in through an Iceland exit node.The challenge exposes its routing configuration (a config file linked from the instance page). Reading it shows the gate is a literal country-code check - if ($geo

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-1e95e320d8`
- Path: `https://picoctfsolutions.com/picoctf-2026-north-south`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2026-north-south

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

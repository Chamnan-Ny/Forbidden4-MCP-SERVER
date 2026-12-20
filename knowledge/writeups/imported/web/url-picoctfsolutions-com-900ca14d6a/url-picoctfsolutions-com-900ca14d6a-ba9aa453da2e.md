# WebSockFish picoCTF 2025 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B130D08276DE8334`
> Repository: url/picoctfsolutions-com-900ca14d6a
> Original path: https://picoctfsolutions.com/picoctf-2025-websockfish
> Source: https://picoctfsolutions.com/picoctf-2025-websockfish
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `authentication_bypass`
**Platform:** picoCTF
**Difficulty:** 

## Description

The chess bot relays evaluation updates over a WebSocket. Instead of playing perfectly, hijack the sendMessage helper in the browser console and feed the server ridiculous evaluation scores. Setup Web Open the site and view-source / open DevTools. In the Network tab filter for WS to see the live WebSocket; in the Sources tab grep the script for sendMessage so you know it's a global function attached to window . Switch to the DevTools Console tab. Because sendMessage is global, calling sendMessage("ping") from the console sends a frame on the same WebSocket the game uses.

## Concept

The chess bot relays evaluation updates over a WebSocket. Instead of playing perfectly, hijack the sendMessage helper in the browser console and feed the server ridiculous evaluation scores. Setup Web Open the site and view-source / open DevTools. In the Network tab filter for WS to see the live WebSocket; in the Sources tab grep the script for sendMessage so you know it's a global function attached to window . Switch to the DevTools Console tab. Because sendMessage is global, calling sendMessage("ping") from the console sends a frame on the same WebSocket the game uses.

## Objective

Reproduce the documented solution for WebSockFish picoCTF 2025 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, python, strings

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Trigger the mate branchObservationsendMessage is attached to window as a global, so the DevTools console can call it directly and send arbitrary WebSocket frames with no UI involved.Sending sendMessage("mate 1") updates the chat to "drown in 1 moves," proving the server accepts arbitrary client messages.bashsendMessage( "mate 1" )What didn't work firstTried: Intercept and replay the WebSocket handsha

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-900ca14d6a`
- Path: `https://picoctfsolutions.com/picoctf-2025-websockfish`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-websockfish

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

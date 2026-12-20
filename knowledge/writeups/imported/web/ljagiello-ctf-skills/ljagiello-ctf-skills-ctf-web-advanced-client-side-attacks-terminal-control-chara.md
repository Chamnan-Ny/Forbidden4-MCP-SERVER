# CTF Web - Advanced Client-Side Attacks - Terminal Control Character Obfuscation (SECCON 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1848ACF9713CEF13`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/client-side-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side-advanced.md#terminal-control-character-obfuscation-seccon-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server responses may hide data using ASCII backspace (0x08) characters. The terminal renders S\x08 as a space (overwrites 'S'), making the flag invisible in normal display. Extract by reading raw bytes:

## Concept

Apply the documented Terminal Control Character Obfuscation (SECCON 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented Terminal Control Character Obfuscation (SECCON 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Server responses may hide data using ASCII backspace (0x08) characters. The terminal renders S\x08 as a space (overwrites 'S'), making the flag invisible in normal display. Extract
- Terminal Control Character Obfuscation (SECCON 2015)

## Tools

python

## Phases

### analysis: Recognize Terminal Control Character Obfuscation (SECCON 2015)

Server responses may hide data using ASCII backspace (0x08) characters. The terminal renders S\x08 as a space (overwrites 'S'), making the flag invisible in normal display. Extract by reading raw bytes:

### exploitation: Terminal Control Character Obfuscation (SECCON 2015)

Apply the documented terminal control character obfuscation (seccon 2015) technique with challenge-specific parameters and inspect the result.

```python
import socket
s = socket.socket()
s.connect((host, port))
data = s.recv(4096)
flag = data.replace(b'\x08', b'').replace(b' ', b'')
# Or: filter only printable chars that aren't followed by backspace
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/client-side-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side-advanced.md#terminal-control-character-obfuscation-seccon-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

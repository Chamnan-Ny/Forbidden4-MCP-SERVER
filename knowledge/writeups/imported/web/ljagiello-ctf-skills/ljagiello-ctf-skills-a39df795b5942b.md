# CTF Web - Node.js Prototype Pollution & VM Escape - Lodash Prototype Pollution to Pug AST Injection (VuwCTF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3A5021EA8759D295`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/node-and-prototype.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/node-and-prototype.md#flatnest-circular-reference-bypass-cve-2023-26135
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Architecture: 1. Pollute Object.prototype.settings to enable JS eval in Happy-DOM 2. Submit HTML with via document.write() (which sets evaluateScripts: true) 3. Script executes in VM, escapes via this.constructor.constructor, gets RCE

## Concept

Architecture: 1. Pollute Object.prototype.settings to enable JS eval in Happy-DOM 2. Submit HTML with via document.write() (which sets evaluateScripts: true) 3. Script executes in VM, escapes via this.constructor.constructor, gets RCE

## Objective

Apply the documented Lodash Prototype Pollution to Pug AST Injection (VuwCTF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Vulnerability: insert() blocks proto/constructor, but seek() (resolves [Circular (path)] values) has NO such checks.
- flatnest Circular Reference Bypass (CVE-2023-26135)
- Library reads optional settings from options object. Caller doesn't provide settings → falls through to Object.prototype.
- Gadget: Library Settings via Prototype Chain
- Architecture: 1. Pollute Object.prototype.settings to enable JS eval in Happy-DOM 2. Submit HTML with via document.write() (which sets evaluateScripts: true) 3. Script executes in
- Full Chain: Prototype Pollution to VM Escape RCE (4llD4y)
- Vulnerable: Lodash < 4.17.5 _.merge() allows prototype pollution via constructor.prototype.
- Lodash Prototype Pollution to Pug AST Injection (VuwCTF 2025)

## Tools

python, file

## Phases

### analysis: Recognize Lodash Prototype Pollution to Pug AST Injection (VuwCTF 2025)

Vulnerable: Lodash < 4.17.5 _.merge() allows prototype pollution via constructor.prototype.

### exploitation: Lodash Prototype Pollution to Pug AST Injection (VuwCTF 2025)

Apply the documented lodash prototype pollution to pug ast injection (vuwctf 2025) technique with challenge-specific parameters and inspect the result.

Documented artifact:
{
  "constructor": {
    "prototype": {
      "block": {
        "type": "Text",
        "line": "1;pug_html+=global.process.mainModule.require('fs').readFileSync('/app/flag.txt').toString();//",
        "val": "x"
      }
    }
  },
  "word": "exploit"
}

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/node-and-prototype.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/node-and-prototype.md#flatnest-circular-reference-bypass-cve-2023-26135
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/node-and-prototype.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/node-and-prototype.md#gadget-library-settings-via-prototype-chain
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/node-and-prototype.md#full-chain-prototype-pollution-to-vm-escape-rce-4lld4y
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/node-and-prototype.md#lodash-prototype-pollution-to-pug-ast-injection-vuwctf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

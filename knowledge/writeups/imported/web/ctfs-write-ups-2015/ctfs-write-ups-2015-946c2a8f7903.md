# Pragyan CTF 2015: Find the flag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D11CB97D69D20E71`
> Repository: ctfs/write-ups-2015
> Original path: pragyan-ctf-2015/web/find_the_flag/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/web/find_the_flag/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Pragyan CTF 2015
**Difficulty:** 

## Description

by polym Unzipping the archive with unzip ctf.zip, we get a bunch of javascript and css files, as well as a PNG. The first thing we do is trying to find the string flag using grep: We see a SHA1 hash sum, 904d553eae0a2a5b82d82fd4f0c7ae6f5fe955f5, which is also the flag. NOTE: 904d553eae0a2a5b82d82fd4f0c7ae6f5fe955f5 is the hashsum of 39giraffes. Source.

## Concept

by polym Unzipping the archive with unzip ctf.zip, we get a bunch of javascript and css files, as well as a PNG. The first thing we do is trying to find the string flag using grep: We see a SHA1 hash sum, 904d553eae0a2a5b82d82fd4f0c7ae6f5fe955f5, which is also the flag. NOTE: 904d553eae0a2a5b82d82fd4f0c7ae6f5fe955f5 is the hashsum of 39giraffes. Source.

## Objective

Reproduce the documented solution for Pragyan CTF 2015: Find the flag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

by polym Unzipping the archive with unzip ctf.zip, we get a bunch of javascript and css files, as well as a PNG. The first thing we do is trying to find the string flag using grep: We see a SHA1 hash sum, 904d553eae0a2a5b82d82fd4f0c7ae6f5fe955f5, which is also the flag. NOTE: 904d553eae0a2a5b82d82fd4f0c7ae6f5fe955f5 is the hashsum of 39giraffes. Source.

```bash
grep -ri flag ctf
ctf/aes.js:l)}})();$(document).ready(function() { $('#flag').html("904d553eae0a2a5b82d82fd4f0c7ae6f5fe955f5"); });CryptoJS.lib.Cipher||function(u){var p=CryptoJS,d=p.lib,l=d.Base,s=d.WordArray,t=d.BufferedBlockAlgorithm,r=p.enc.Base64,w=p.algo.EvpKDF,v=d.Cipher=t.extend({cfg:l.extend(),createEncryptor:function(e,a){return this.create(this._ENC_XFORM_MODE,e,a)},createDecryptor:function(e,a){return this.create(this._DEC_XFORM_MODE,e,a)},init:function(e,a,b){this.cfg=this.cfg.extend(b);this._xformMode=e;this._key=a;this.reset()},reset:function(){t.reset.call(this);this._doReset()},process:function(e){this._append(e);return this._process()},
ctf/gumby.css:.icon-flag.icon-left a:before, .icon-flag.icon-right a:after, i.icon-flag:before { content: "\\2691"; height: inherit; }
```

**Expected:** We see a SHA1 hash sum, 904d553eae0a2a5b82d82fd4f0c7ae6f5fe955f5, which is also the flag.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `pragyan-ctf-2015/web/find_the_flag/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/web/find_the_flag/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

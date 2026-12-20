# gg no re

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0157D7FDDB75D442`
> Repository: apoirrier/CTFs-writeups
> Original path: AUCTF2020/Web/gg_no_re.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Web/gg_no_re.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** AUCTF 2020
**Difficulty:** 

## Description

http://challenges.auctf.com:30022 A junior dev built this site but we want you to test it before we send it to production.

## Concept

Reproduce the documented solution for gg no re and recover the flag.

## Objective

Reproduce the documented solution for gg no re and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Solution
- Solution (command 2)

## Tools

file

## Phases

### exploitation: Solution

The website if a simple html page, but looking at the source code, we see that it has a line So I look for the file in the url, it gives This is unreadable, but looking at the first line I see some string that look like base64. I decode the first one with https://www.asciitohex.com/, it gives Make a GET request to /hidden/nextstep.php. So I go to http://challenges.auctf.com:30022/hidden/nextstep.php, which doesn't give us much, simple html page. I look for Network tab in the Inspector and look a

Documented artifact:
authentication.js

**Expected:** we see that it has a line So I look for the file in the url, it gives This is unreadable, but looking at the first line I see some string that look like base64.

### exploitation: Solution (command 2)

The website if a simple html page, but looking at the source code, we see that it has a line So I look for the file in the url, it gives This is unreadable, but looking at the first line I see some string that look like base64. I decode the first one with https://www.asciitohex.com/, it gives Make a GET request to /hidden/nextstep.php. So I go to http://challenges.auctf.com:30022/hidden/nextstep.php, which doesn't give us much, simple html page. I look for Network tab in the Inspector and look a

```js
var _0x44ff=['TWFrZSBhIEdFVCByZXF1ZXN0IHRvIC9oaWRkZW4vbmV4dHN0ZXAucGhw','aW5jbHVkZXM=','bGVuZ3Ro','bG9n'];(function(_0x43cf52,_0x44ff2a){var _0x2ad1c9=function(_0x175747){while(--_0x175747){_0x43cf52['push'](_0x43cf52['shift']());}};_0x2ad1c9(++_0x44ff2a);}(_0x44ff,0x181));var _0x2ad1=function(_0x43cf52,_0x44ff2a){_0x43cf52=_0x43cf52-0x0;var _0x2ad1c9=_0x44ff[_0x43cf52];if(_0x2ad1['UmZuYF']===undefined){(function(){var _0x4760ee=function(){var _0x335dc0;try{_0x335dc0=Function('return\x20(function()\x20'+'{}.constructor(\x22return\x20this\x22)(\x20)'+');')();}catch(_0x3b3b3e){_0x335dc0=window;}return _0x335dc0;};var _0x1ecd5c=_0x4760ee();var _0x51e136='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=';_0x1ecd5c['atob']||(_0x1ecd5c['atob']=function(_0x218781){var _0x1c7e70=String(_0x218781)['replace'](/=+$/,'');var _0x1fccf7='';for(var _0x2ca4ce=0x0,_0x55266e,_0x546327,_0x17b8a3=0x0;_0x546327=_0x1c7e70['charAt'](_0x17b8a3++);~_0x546327&&(_0x55266e=_0x2ca4ce%0x4?_0x55266e*0x40+_0x546327:_0x546327,_0x2ca4ce++%0x4)?_0x1fccf7+=String['fromCharCode'](0xff&_0x55266e>>(-0x2*_0x2ca4ce&0x6)):0x0){_0x546327=_0x51e136['indexOf'](_0x546327);}return _0x1fccf7;});}());_0x2ad1['hdhzHi']=function(_0x5d9b5f){var _0x24b0b1=atob(_0x5d9b5f);var _0x5c5f21=[];for(var _0x390988=0x0,_0xd8eac0=_0x24b0b1['length'];_0x390988=0x5&&_0x3b3b3e[_0x2ad1('0x0')]('$');}
```

**Expected:** we see that it has a line So I look for the file in the url, it gives This is unreadable, but looking at the first line I see some string that look like base64.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `AUCTF2020/Web/gg_no_re.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Web/gg_no_re.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

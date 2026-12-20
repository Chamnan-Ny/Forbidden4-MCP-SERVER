# fixpoint

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A5AD78D8EF47BDF9`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/BuckeyeCTF/2024/misc/fixpoint/readme.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/BuckeyeCTF/2024/misc/fixpoint/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Ctfs
**Difficulty:** 

## Description

base64(base64(base64(base64(...)))) Fun fact (September 27): If you take any string, you and base64 encode it repeatedly, you will eventually get to the string Vm0wd2QyUXlVWGxWV0d4V1YwZDRWMVl3WkRSV01WbDNXa1JTVjA..., which I think is fairly neat. But that is for the standard and boring base64 alphabet (ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/). I said to myself, what if I use a different base64 alphabet? So I made my own base64 alphabet, which is (In which the question marks are for you to figure out.) When using my alphabet, base64 encoding any string repeatedly eventually gives you I challenge you to determine using the above information what is my custom base64 alphabet.

## Concept

base64(base64(base64(base64(...)))) Fun fact (September 27): If you take any string, you and base64 encode it repeatedly, you will eventually get to the string Vm0wd2QyUXlVWGxWV0d4V1YwZDRWMVl3WkRSV01WbDNXa1JTVjA..., which I think is fairly neat. But that is for the standard and boring base64 alphabet (ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/). I said to myself, what if I use a different base64 alphabet? So I made my own base64 alphabet, which is (In which the question marks are for you to figure out.) When using my alphabet, base64 encoding any string repeatedly eventually gives you I challenge you to determine using the above information what is my custom base64 alphabet.

## Objective

Reproduce the documented solution for fixpoint and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
NslSBwm6YNHHNreCNsmojw8zY9nGVzep9NoJ5LHpH3b8NKnQlB2Ca{XzIxeUyR85Y{COjRD09P4mFEAAFACZlAo0jwnGBrj7UAbwYBHDjBDEjBlMY{DWkE46YrVtaKh6ABDdVLoty{5Gjr5DMrmSNAo05DVu5NjR93m9VEDqMfHcjr5rAr2WVPo0lBVGaxA{N3mvBw8cYzbL5DHLlB8GBxrzYNo95B52N9HCIR4Ol3mcaxm3AocWkE2tArVeF{D0NxlvVrm6UElHFKmklB5CNE2tU{VtFPmp9B8WUNAtlNmUUBefyACwNR7zY9leFEwzj9nxARvDks5caoHo5sv{k{8ZYPH9aKwRABASy{HqY9vSjxAfNrBOVDA0As5EBEL7UBCZALAUj35SNKLAABmoHsocj6VUBxVp9NoSHBHDV64GU98ZjAmR5Evzl9leYweWl3lRFRv0UD4HB{X8IBv6BrDtjAl8Fwe29NoRBR4Zj9HUarmgAr5ck{DzlBAt5B76ABmf9rDkjAAGkzANNrvkjBDtY9nCaRnxMxH9ABmZAsb8NKnNy{mC5DIRl{VAUNeMMrDvBxADVs4SU92o93VoAR7zYDmEBsI7ABjwy{m09femjsIRjsm{VE4cYfeEVRBOUB8WBrmylD4GUBeAI3mvHwDOl9luFw5pY{mcVfAtlzHcjKLKU3m{MR4cjBVuFrDUNsmRMR4t5P5HU98fIAmJF{LZyfocjKLMj3ldU{8qYr88FRLflB5mBK20ArDANKAlN3m{VrmZjB59az5NANrOYzrzAKncBxVp9B5v5BmzyNVcjK46F3vvkfoKH9LGawoyMslvFLHDlElHHKADAomtNLAtUDVtaKL8Y{jw5LAtHBDmkRLRyPV{NR78YPAEVzA793vvILHKj35SFrexMrvkyLBzY3vlBx5xMrm9VBHO5DAUaRLyNACwVfAjlBeAUNeKyBDvyrH0ND48HKnxMrvkN9hzYE5AFze293CZU{Hy...

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/BuckeyeCTF/2024/misc/fixpoint/readme.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/BuckeyeCTF/2024/misc/fixpoint/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

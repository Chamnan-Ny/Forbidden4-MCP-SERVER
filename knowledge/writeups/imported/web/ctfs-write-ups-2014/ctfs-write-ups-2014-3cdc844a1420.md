# ASIS Cyber Security Contest Quals 2014: Hidden flag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4339A4B24EF934A7`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-quals-2014/hidden-flag/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/hidden-flag/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Asis CTF Quals 2014
**Difficulty:** 

## Description

The detail page for this challenge (available only after login) sends the following HTTP headers: The x-flag: ASIS_b6b?244608c2?c2e869cb56?67b64?b1 header value looks like a flag, except four hexadecimal digits have been replaced with question marks. We’ll have to find the right combination of digits, but there are 65,536 possibilities (16 possibilities for each of the 4 digits, i.e. 16 to the power of 4). We definitely cannot submit all of these manually… Luckily, the challenge detail page contains some JavaScript that validates the flag before submitting it to the server: It looks like the entered flag gets hashed using SHA-256 twice, and is then compared to the value of the element with n

## Concept

The detail page for this challenge (available only after login) sends the following HTTP headers: The x-flag: ASIS_b6b?244608c2?c2e869cb56?67b64?b1 header value looks like a flag, except four hexadecimal digits have been replaced with question marks. We’ll have to find the right combination of digits, but there are 65,536 possibilities (16 possibilities for each of the 4 digits, i.e. 16 to the power of 4). We definitely cannot submit all of these manually… Luckily, the challenge detail page contains some JavaScript that validates the flag before submitting it to the server: It looks like the entered flag gets hashed using SHA-256 twice, and is then compared to the value of the element with n

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Quals 2014: Hidden flag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python

## Phases

### analysis: Write-up

The detail page for this challenge (available only after login) sends the following HTTP headers: The x-flag: ASIS_b6b?244608c2?c2e869cb56?67b64?b1 header value looks like a flag, except four hexadecimal digits have been replaced with question marks. We’ll have to find the right combination of digits, but there are 65,536 possibilities (16 possibilities for each of the 4 digits, i.e. 16 to the power of 4). We definitely cannot submit all of these manually… Luckily, the challenge detail page cont

Documented artifact:
Connection: keep-alive
Content-Encoding: gzip
Content-Language: en-us
Content-Type: text/html; charset=utf-8
Date: Sat, 10 May 2014 13:33:37 GMT
Server: nginx
Transfer-Encoding: chunked
Vary: Cookie, Accept-Language
X-Content-Type-Options: nosniff
x-flag: ASIS_b6b?244608c2?c2e869cb56?67b64?b1
X-Frame-Options: SAMEORIGIN
X-Hacker: Don't Be A Jerk
X-Powered-By: ASIS
X-XSS-Protection: 1; mode = block

### analysis: Write-up (command 2)

The detail page for this challenge (available only after login) sends the following HTTP headers: The x-flag: ASIS_b6b?244608c2?c2e869cb56?67b64?b1 header value looks like a flag, except four hexadecimal digits have been replaced with question marks. We’ll have to find the right combination of digits, but there are 65,536 possibilities (16 possibilities for each of the 4 digits, i.e. 16 to the power of 4). We definitely cannot submit all of these manually… Luckily, the challenge detail page cont

```js
$('flag_submission').submit(function(e){
  e.preventDefault();
  var shaObj = new jsSHA(document.forms["flag_submission"]["id_flag"].value, "TEXT");
  var hash = shaObj.getHash("SHA-256", "HEX");
  var shaObj2 = new jsSHA(hash, "TEXT");
  var hash2 = shaObj2.getHash("SHA-256", "HEX");
  if (document.forms["flag_submission"]["check"].value !== hash2) {
    if ($("#id_flag").next().length == 0){
      $('').insertAfter('#id_flag');
    }
    // …
  }
  // …
});
```

### analysis: Write-up (command 3)

The detail page for this challenge (available only after login) sends the following HTTP headers: The x-flag: ASIS_b6b?244608c2?c2e869cb56?67b64?b1 header value looks like a flag, except four hexadecimal digits have been replaced with question marks. We’ll have to find the right combination of digits, but there are 65,536 possibilities (16 possibilities for each of the 4 digits, i.e. 16 to the power of 4). We definitely cannot submit all of these manually… Luckily, the challenge detail page cont

Documented artifact:

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-quals-2014/hidden-flag/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/hidden-flag/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

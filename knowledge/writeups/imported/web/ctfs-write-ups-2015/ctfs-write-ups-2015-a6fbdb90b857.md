# CodeGate General CTF 2015: Owlur

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81913F4E5B0B1E60`
> Repository: ctfs/write-ups-2015
> Original path: codegate-ctf-2015/web/owlur/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/codegate-ctf-2015/web/owlur/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Codegate CTF 2015
**Difficulty:** 

## Description

by stypr First of all, there is a LFI vulnerability in a GET parameter by testing parameters in the index.php. As you analyze the mode parameter, you can see that the code executes in the form of include(null_filter($var).".php");. At this rate, trying php://filter on the parameter would leak out the sourcecode of the upload.php and other files. payload: (index.php?mode=php://filter/convert.base64-encode/resource=upload) As we look further of how upload.php works, we find out that the file checks for the extension, but does not check its contents of the uploaded file. Based on this information, we can think about zipping the file and load the php script from the zip file. The possible payloa

## Concept

by stypr First of all, there is a LFI vulnerability in a GET parameter by testing parameters in the index.php. As you analyze the mode parameter, you can see that the code executes in the form of include(null_filter($var).".php");. At this rate, trying php://filter on the parameter would leak out the sourcecode of the upload.php and other files. payload: (index.php?mode=php://filter/convert.base64-encode/resource=upload) As we look further of how upload.php works, we find out that the file checks for the extension, but does not check its contents of the uploaded file. Based on this information, we can think about zipping the file and load the php script from the zip file. The possible payloa

## Objective

Reproduce the documented solution for CodeGate General CTF 2015: Owlur and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

by stypr First of all, there is a LFI vulnerability in a GET parameter by testing parameters in the index.php. As you analyze the mode parameter, you can see that the code executes in the form of include(null_filter($var).".php");. At this rate, trying php://filter on the parameter would leak out the sourcecode of the upload.php and other files. payload: (index.php?mode=php://filter/convert.base64-encode/resource=upload) As we look further of how upload.php works, we find out that the file check

Documented artifact:
GET: index.php?zip:///var/www/owlur/owlur-upload-zzzzzz/tqpmLQ2.jpg%23stypr

Response:
owlur
pwning complete by stypr
FLAG->PHP fILTerZ aR3 c00l buT i pr3f3r f1lt3r 0xc0ffee

**Expected:** returned_filename_from_upload_php*.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `codegate-ctf-2015/web/owlur/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/codegate-ctf-2015/web/owlur/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

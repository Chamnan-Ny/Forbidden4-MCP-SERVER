# It is my Birthday

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD45BC780C2DA3F6`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/It_is_my_Birthday.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/It_is_my_Birthday.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** picoCTF
**Difficulty:** 

## Description

I sent out 2 invitations to all of my friends for my birthday! I'll know if they get stolen because the two invites look similar, and they even have the same md5 hash, but they are slightly different! You wouldn't believe how long it took me to find a collision. Anyway, see if you're invited by submitting 2 PDFs to my website.

## Concept

I sent out 2 invitations to all of my friends for my birthday! I'll know if they get stolen because the two invites look similar, and they even have the same md5 hash, but they are slightly different! You wouldn't believe how long it took me to find a collision. Anyway, see if you're invited by submitting 2 PDFs to my website.

## Objective

Reproduce the documented solution for It is my Birthday and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, strings, file

## Phases

### exploitation: Solution

The attached website has a form where we can upload two files: Let's start exploring the logic by uploading the same text file twice: The website identifies that we've uploaded a text file. How does it determine what kind of file we're uploading? The simplest way would be using the file extension. We passed the "PDF" check, now the website complains that the files are equal, which is true. Note that according to the form action, this is a PHP site. PHP has a known "gotcha" (nicknamed "Magic Hash

Documented artifact:

  
  
    
      See if you are invited to my party!

### exploitation: Solution (command 2)

The attached website has a form where we can upload two files: Let's start exploring the logic by uploading the same text file twice: The website identifies that we've uploaded a text file. How does it determine what kind of file we're uploading? The simplest way would be using the file extension. We passed the "PDF" check, now the website complains that the files are equal, which is true. Note that according to the form action, this is a PHP site. PHP has a known "gotcha" (nicknamed "Magic Hash

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/It_is_my_Birthday]
└─$ echo test > test.txt

┌──(user@kali)-[/media/sf_CTFs/pico/It_is_my_Birthday]
└─$ curl -F 'file1=@test.txt'  -F 'file2=@test.txt' -F 'submit=Upload' http://mercury.picoctf.net:50970/index.php
Not a PDF!
```

### exploitation: Solution (command 3)

The attached website has a form where we can upload two files: Let's start exploring the logic by uploading the same text file twice: The website identifies that we've uploaded a text file. How does it determine what kind of file we're uploading? The simplest way would be using the file extension. We passed the "PDF" check, now the website complains that the files are equal, which is true. Note that according to the form action, this is a PHP site. PHP has a known "gotcha" (nicknamed "Magic Hash

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/It_is_my_Birthday]
└─$ mv test.txt test.pdf

┌──(user@kali)-[/media/sf_CTFs/pico/It_is_my_Birthday]
└─$ curl -F 'file1=@test.pdf'  -F 'file2=@test.pdf' -F 'submit=Upload' http://mercury.picoctf.net:50970/index.php
Files are not different!
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/It_is_my_Birthday.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/It_is_my_Birthday.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Careers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B783A23E7BF1EA4`
> Repository: Dvd848/CTFs
> Original path: 2021_IntentCTF/Careers.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_IntentCTF/Careers.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** 2021 IntentCTF
**Difficulty:** 

## Description

We got hacked, We're trying to indentify the ROOT cause. If you are a l33t h4x0r, please upload your resume.

## Concept

We got hacked, We're trying to indentify the ROOT cause. If you are a l33t h4x0r, please upload your resume.

## Objective

Reproduce the documented solution for Careers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, file

## Phases

### exploitation: Solution

The attached website allows uploading CVs: All we need to do is zip our CV and upload it: Once we do, we get the following message: We can visit that link and see that our CV was extracted there: This is a PHP site, so we should start by trying to upload a PHP file. However, those don't seem to get extracted to the upload directory. The next best thing would be an .htaccess file that executes PHP: Once uploaded, we get:

Documented artifact:

    
      Careers, CV Upload Page
      
        Upload your CV using txt format only, please archive the files using zip format.

### exploitation: Solution (command 2)

The attached website allows uploading CVs: All we need to do is zip our CV and upload it: Once we do, we get the following message: We can visit that link and see that our CV was extracted there: This is a PHP site, so we should start by trying to upload a PHP file. However, those don't seem to get extracted to the upload directory. The next best thing would be an .htaccess file that executes PHP: Once uploaded, we get:

```bash
┌──(user@kali)-[/media/sf_CTFs/intent/Careers]
└─$ echo "This is a test." > test.txt

┌──(user@kali)-[/media/sf_CTFs/intent/Careers]
└─$ zip test.zip test.txt
  adding: test.txt (stored 0%)
```

### exploitation: Solution (command 3)

The attached website allows uploading CVs: All we need to do is zip our CV and upload it: Once we do, we get the following message: We can visit that link and see that our CV was extracted there: This is a PHP site, so we should start by trying to upload a PHP file. However, those don't seem to get extracted to the upload directory. The next best thing would be an .htaccess file that executes PHP: Once uploaded, we get:

Documented artifact:
Thank you!, our recruiter will contact you ASAP, your candinate ID is: 37a0e2f4f4999c7aaadfe6b3009354f7,
			37a0e2f4f4999c7aaadfe6b3009354f7 Files

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_IntentCTF/Careers.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_IntentCTF/Careers.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

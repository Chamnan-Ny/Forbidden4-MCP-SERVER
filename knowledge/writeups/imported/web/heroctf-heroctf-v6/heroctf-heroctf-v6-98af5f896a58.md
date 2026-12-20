# Jinjatic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1F9D50534EEAB1C6`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Web/Jinjatic/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Web/Jinjatic/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

A platform that allows users to render welcome email's template for a given customer, sounds great no ? Deploy on deploy.heroctf.fr Format : <REDACTED_FLAG> Author : Worty

## Concept

A platform that allows users to render welcome email's template for a given customer, sounds great no ? Deploy on deploy.heroctf.fr Format : <REDACTED_FLAG> Author : Worty

## Objective

Reproduce the documented solution for Jinjatic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up
- Write Up (command 2)
- Write Up (command 3)

## Phases

### analysis: Write Up

The platform is using jinja2 to render email templates that is vulnerable to SSTI : So we can inject payloads like test+{{7*7}}@heroctf.fr But, as the email is verified by pydantic, and that double quotes are disables by default, we canno't use payloads like : test+{{lipsum.globals.os.system('id')}}@heroctf.fr If we read the pydantic source code, we see that it is using the module email-validator that is fully compliant with the email RFC. With this in mind, email may have two shapes : So, for p

```py
return Template(email_template%(email)).render()
```

**Expected:** we see that it is using the module email-validator that is fully compliant with the email RFC.

### analysis: Write Up (command 2)

The platform is using jinja2 to render email templates that is vulnerable to SSTI : So we can inject payloads like test+{{7*7}}@heroctf.fr But, as the email is verified by pydantic, and that double quotes are disables by default, we canno't use payloads like : test+{{lipsum.globals.os.system('id')}}@heroctf.fr If we read the pydantic source code, we see that it is using the module email-validator that is fully compliant with the email RFC. With this in mind, email may have two shapes : So, for p

Documented artifact:
worty@heroctf.fr
"Worty"

**Expected:** we see that it is using the module email-validator that is fully compliant with the email RFC.

### analysis: Write Up (command 3)

The platform is using jinja2 to render email templates that is vulnerable to SSTI : So we can inject payloads like test+{{7*7}}@heroctf.fr But, as the email is verified by pydantic, and that double quotes are disables by default, we canno't use payloads like : test+{{lipsum.globals.os.system('id')}}@heroctf.fr If we read the pydantic source code, we see that it is using the module email-validator that is fully compliant with the email RFC. With this in mind, email may have two shapes : So, for p

Documented artifact:
"Worty test+{{lipsum.__globals__.os.popen('/getflag').read()}}@heroctf.fr"

**Expected:** we see that it is using the module email-validator that is fully compliant with the email RFC.

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Web/Jinjatic/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Web/Jinjatic/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

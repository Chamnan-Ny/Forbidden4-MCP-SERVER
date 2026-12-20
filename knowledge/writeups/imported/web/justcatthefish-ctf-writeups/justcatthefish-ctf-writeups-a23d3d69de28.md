# piyosay writeup | SECCON 2022

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BC26EF38D9D82ED5`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-11-12-SECCONQuals/piyosay/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/piyosay/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** 2022 11 12 SECCONQuals
**Difficulty:** 

## Description

There is a Trusted Types policy for creating HTMLs which makes use of DOMPurify. However, there is a bug that replaces flag with <REDACTED_FLAG> and we can abuse it to escape from quotes. Imagine a safe code like: After replacement, it will become: which is an XSS - http://piyosay.seccon.games:3000/result?message=<REDACTED_FLAG>%0a%3Cstyle/onload=alert()%3E%22%3E. However, the flag is removed from the cookie so we need to somehow access it. We found out that DOMPurify.removed will contain the removed flag, so we just read it and sent to our server, with: After sending http://web:3000/result?message=SECCON{'> to the bot, we've got the flag: <REDACTED_FLAG>

## Concept

There is a Trusted Types policy for creating HTMLs which makes use of DOMPurify. However, there is a bug that replaces flag with <REDACTED_FLAG> and we can abuse it to escape from quotes. Imagine a safe code like: After replacement, it will become: which is an XSS - http://piyosay.seccon.games:3000/result?message=<REDACTED_FLAG>%0a%3Cstyle/onload=alert()%3E%22%3E. However, the flag is removed from the cookie so we need to somehow access it. We found out that DOMPurify.removed will contain the removed flag, so we just read it and sent to our server, with: After sending http://web:3000/result?message=SECCON{'> to the bot, we've got the flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for piyosay writeup | SECCON 2022 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Quick overview
- Quick overview (command 2)
- Quick overview (command 3)

## Phases

### analysis: Quick overview

There is a Trusted Types policy for creating HTMLs which makes use of DOMPurify. However, there is a bug that replaces flag with <REDACTED_FLAG> and we can abuse it to escape from quotes. Imagine a safe code like: After replacement, it will become: which is an XSS - http://piyosay.seccon.games:3000/result?message=<REDACTED_FLAG>%0a%3Cstyle/onload=alert()%3E%22%3E. However, the flag is removed from the cookie so we need to somehow access it. We found out that DOMPurify.removed will co

```js
trustedTypes.createPolicy("default", {
      createHTML: (unsafe) => {
        return DOMPurify.sanitize(unsafe)
          .replace(/SECCON{.+}/g, () => {
            // Delete a secret in RegExp
            "".match(/^$/);
            return "<REDACTED_FLAG>";
          });
      },
    });
```

### analysis: Quick overview (command 2)

There is a Trusted Types policy for creating HTMLs which makes use of DOMPurify. However, there is a bug that replaces flag with <REDACTED_FLAG> and we can abuse it to escape from quotes. Imagine a safe code like: After replacement, it will become: which is an XSS - http://piyosay.seccon.games:3000/result?message=<REDACTED_FLAG>%0a%3Cstyle/onload=alert()%3E%22%3E. However, the flag is removed from the cookie so we need to somehow access it. We found out that DOMPurify.removed will co

Documented artifact:
SECCON{">

### analysis: Quick overview (command 3)

There is a Trusted Types policy for creating HTMLs which makes use of DOMPurify. However, there is a bug that replaces flag with <REDACTED_FLAG> and we can abuse it to escape from quotes. Imagine a safe code like: After replacement, it will become: which is an XSS - http://piyosay.seccon.games:3000/result?message=<REDACTED_FLAG>%0a%3Cstyle/onload=alert()%3E%22%3E. However, the flag is removed from the cookie so we need to somehow access it. We found out that DOMPurify.removed will co

Documented artifact:
<REDACTED_FLAG>
">

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-11-12-SECCONQuals/piyosay/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/piyosay/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

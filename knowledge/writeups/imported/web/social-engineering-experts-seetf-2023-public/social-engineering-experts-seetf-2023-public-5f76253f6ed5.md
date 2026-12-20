# Sourceful Guessless Web

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-496AC339FB20B7D5`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/web/sourceful-guessless-web/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/sourceful-guessless-web/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

Last year, Sourceless Guessy Web was a big hit. This year, we are going to make it even better. We are going to make it sourceful and guessless. Unfortunately my dog ate one line of my code, so you probably won't be able to get the flag now. I will try to fix it as soon as possible.

## Concept

Last year, Sourceless Guessy Web was a big hit. This year, we are going to make it even better. We are going to make it sourceful and guessless. Unfortunately my dog ate one line of my code, so you probably won't be able to get the flag now. I will try to fix it as soon as possible.

## Objective

Reproduce the documented solution for Sourceful Guessless Web and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Reading the Flag

## Tools

file, docker

## Phases

### exploitation: Solution

There's not a lot of source code to analyse for this challenge. The important part is that we are able to control php.ini directives. From the documentation, only PHP_INI_USER or PHP_INI_ALL directives can be changed through ini_set(). Looking at the list of directives with PHP_INI_USER or PHP_INI_ALL, one of the interesting directives is assert.callback: User function to call on failed assertions. We can use this directive to call a function of our choice when assert() fails. This is useful bec

```php
$flag =  "SEE{...}";

if (isset($_GET['flag']) && preg_match("/^SEE{.*}$/", $_GET['flag'])) {
    $flag = $_GET['flag'];

    if (isset($_GET['debug']) && isset($_GET['config'])) {
        foreach ($_GET['config'] as $key => $value) {
            ini_set($key, $value);
        }
    }
}

assert(preg_match("/^SEE{.*}$/", $flag), NULL);
```

**Fallback:** when assert() fails.

### flag_recovery: Reading the Flag

Great, we can now trigger our assert.callback. But which function do we call? A closer look at the documentation tells us that the function receives the following arguments: Since the first argument is the filename in which assert() is called, we can use this to read the current page's source code. Among the file reading functions, readfile() will read a file and write it directly to the output buffer. Final exploit: /?debug&flag=<REDACTED_FLAG>&config[pcre.backtrack_limit]=0&config[assert.callback]=r

```php
assert_callback(
    string $file,
    int $line,
    string $assertion,
    string $description = ?
): void
```

**Expected:** output buffer.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/web/sourceful-guessless-web/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/sourceful-guessless-web/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

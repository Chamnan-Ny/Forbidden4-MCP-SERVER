# Challenge Writeup: Exploiting Array Injection in PHP Login

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3F80833A079ADCE5`
> Repository: ZeroDay-AGH/cyber-kampus-ctf-25-writeups
> Original path: square_invaders/README.md
> Source: https://github.com/ZeroDay-AGH/cyber-kampus-ctf-25-writeups/blob/a16b35c70c9fa1661f2997019b57770b3cbf17f8/square_invaders/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The challenge involves a PHP login form that checks the username and password via $_GET parameters:

## Concept

The login compares $_GET['user'] and $_GET['password'] loosely using ==. The strval() cast in the md5 check only converts the variable to a string but PHP converts arrays to the string "Array". If the attacker sends user[] or password[] as arrays, strval() returns "Array" instead of causing an error. This leads to a type juggling vulnerability: The loose equality $user == $password can be true for crafted inputs. The md5(strval(...)) check compares "Array" hashes, which match.

## Objective

Reproduce the documented solution for Challenge Writeup: Exploiting Array Injection in PHP Login and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge Overview
- Exploit Steps
- Exploit Steps (command 2)

## Tools

strings

## Phases

### analysis: Challenge Overview

The challenge involves a PHP login form that checks the username and password via $_GET parameters:

```php
if (isset($_GET['user']) && isset($_GET['password'])) {
    if ($_GET['user'] == $_GET['password'])
        echo "❌ Username and password cannot be the same.";
    elseif (md5(strval($_GET['user'])) === md5(strval($_GET['password']))) {
        $_SESSION['logged_in'] = true;
        header("Location: admin.php");
        exit;
    } else {
        echo "❌ Invalid username or password. Please try again.";
    }
}
```

### exploitation: Exploit Steps

1. Send a request with array parameters for user and password: 2. This will initially cause a PHP warning or error on the first request because PHP expects strings but receives arrays. 3. On refreshing the request, PHP internally casts arrays to the string "Array" when strval() is applied. 4. Since both strval($_GET['user']) and strval($_GET['password']) become the string "Array", their md5 hashes match: 5. The condition passes and you get logged in, redirecting to admin.php.

Documented artifact:
http://localhost:4000/index.php?user[]=abcdef&password[]=abedfr

### exploitation: Exploit Steps (command 2)

1. Send a request with array parameters for user and password: 2. This will initially cause a PHP warning or error on the first request because PHP expects strings but receives arrays. 3. On refreshing the request, PHP internally casts arrays to the string "Array" when strval() is applied. 4. Since both strval($_GET['user']) and strval($_GET['password']) become the string "Array", their md5 hashes match: 5. The condition passes and you get logged in, redirecting to admin.php.

Documented artifact:
md5("Array") === md5("Array")

## Source

- Repository: `ZeroDay-AGH/cyber-kampus-ctf-25-writeups`
- Path: `square_invaders/README.md`
- Commit: `a16b35c70c9fa1661f2997019b57770b3cbf17f8`
- URL: https://github.com/ZeroDay-AGH/cyber-kampus-ctf-25-writeups/blob/a16b35c70c9fa1661f2997019b57770b3cbf17f8/square_invaders/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

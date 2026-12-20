# SQL Builder (by @Alemmi)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FFD197AB8379C1C7`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/web/hard/sql-builder/walkthrough.md
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/web/hard/sql-builder/walkthrough.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

The challenge consists of a single PHP file with a simple SQL builder implementation. The script accepts two query parameters: col where Then the script performs a prepared statement: To read the flag, the attacker must execute the /readflag binary and interact with it.

## Concept

The challenge consists of a single PHP file with a simple SQL builder implementation. The script accepts two query parameters: col where Then the script performs a prepared statement: To read the flag, the attacker must execute the /readflag binary and interact with it.

## Objective

Reproduce the documented solution for SQL Builder (by @Alemmi) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Fix for `'
- Fix for `'` (command 2)
- Fix for `'` (command 3)
- RCE

## Tools

curl, file

## Phases

### analysis: Fix for `'`

Each ? will be substituted with $arg by PDO, and all ' will be escaped. So the file path must be inserted directly into $col, and the second parameter must be used to close the final '. The query before substitution is: Then the first parameter is applied (note the ' around it): Finally the second parameter is applied: This is valid SQL syntax. The query writes a single ? into z.php. At this point, we have arbitrary file write with arbitrary file names.

```php
$col = "\\?\\?/var/www/html/z.php';--\x00";
$where = "id:`FROM(SELECT 0x3f AS`'`)`,name:`INTO OUTFILE";
```

### analysis: Fix for `'` (command 2)

Each ? will be substituted with $arg by PDO, and all ' will be escaped. So the file path must be inserted directly into $col, and the second parameter must be used to close the final '. The query before substitution is: Then the first parameter is applied (note the ' around it): Finally the second parameter is applied: This is valid SQL syntax. The query writes a single ? into z.php. At this point, we have arbitrary file write with arbitrary file names.

Documented artifact:
SELECT `??/var/www/html/z.php';--\0` FROM users [...]

### analysis: Fix for `'` (command 3)

Each ? will be substituted with $arg by PDO, and all ' will be escaped. So the file path must be inserted directly into $col, and the second parameter must be used to close the final '. The query before substitution is: Then the first parameter is applied (note the ' around it): Finally the second parameter is applied: This is valid SQL syntax. The query writes a single ? into z.php. At this point, we have arbitrary file write with arbitrary file names.

Documented artifact:
SELECT `'` FROM(SELECT 0x3f AS`'`)`'?/var/www/html/z.php';--\0` FROM users [...]

### exploitation: RCE

Because of the length restriction, we cannot write a full PHP script, but we have enough space for: This code executes the * command in bash. With globbing, bash expands * to all files in the current directory and runs them as a command (in ASCII order). For example: Using this trick, we can build arbitrary bash commands.. By leveraging eval and environment variables, we can chain commands: From here, we can establish a reverse shell to run /readflag. Alternatively, since /dev/urandom may produc

### exploitation: RCE (command 2)

Because of the length restriction, we cannot write a full PHP script, but we have enough space for: This code executes the * command in bash. With globbing, bash expands * to all files in the current directory and runs them as a command (in ASCII order). For example: Using this trick, we can build arbitrary bash commands.. By leveraging eval and environment variables, we can chain commands: From here, we can establish a reverse shell to run /readflag. Alternatively, since /dev/urandom may produc

```bash
ls
.
..
cat
user.php
*
[content of user.php]
```

### exploitation: RCE (command 3)

Because of the length restriction, we cannot write a full PHP script, but we have enough space for: This code executes the * command in bash. With globbing, bash expands * to all files in the current directory and runs them as a command (in ASCII order). For example: Using this trick, we can build arbitrary bash commands.. By leveraging eval and environment variables, we can chain commands: From here, we can establish a reverse shell to run /readflag. Alternatively, since /dev/urandom may produc

```bash
ls
.
..
eval
$ff=...
$fg=$ff..
$fh=$fg..
[..]
$g=eval $fh
sh -c "\$fh";
user.php
```

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/web/hard/sql-builder/walkthrough.md`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/web/hard/sql-builder/walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

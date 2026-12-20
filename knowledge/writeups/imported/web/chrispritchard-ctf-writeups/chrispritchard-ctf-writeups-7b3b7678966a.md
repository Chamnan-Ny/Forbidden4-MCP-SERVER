# Injectics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-723543BAA086AA60`
> Repository: ChrisPritchard/ctf-writeups
> Original path: tryhackme-rooms/injectics.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/injectics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** TryHackMe
**Difficulty:** 

## Description

the first login form which you bypass with ||(select 1)|| or similar can be used with a script or burp intruder to leak the pre-reset passwords for the two users, allowing you to log in directly to the admin panel. this can be done because the filter (shown below under source code), uses $password = <REDACTED_SECRET>"AND", "OR", "UNION"], "", $password);. in theory this would prevent a call like select password from users as it would turn password into passwrd, breaking the query. however, if instead you tried select passwoorrd from users (note the or between the or), the replace will turn passwoorrd into password, and the query will be functional this is not dissimilar to using ....// to bypas

## Concept

the first login form which you bypass with ||(select 1)|| or similar can be used with a script or burp intruder to leak the pre-reset passwords for the two users, allowing you to log in directly to the admin panel. this can be done because the filter (shown below under source code), uses $password = <REDACTED_SECRET>"AND", "OR", "UNION"], "", $password);. in theory this would prevent a call like select password from users as it would turn password into passwrd, breaking the query. however, if instead you tried select passwoorrd from users (note the or between the or), the replace will turn passwoorrd into password, and the query will be functional this is not dissimilar to using ....// to bypas

## Objective

Reproduce the documented solution for Injectics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- special trick: using the first login form to skip to step 5
- reading source code
- reading source code (command 2)

## Tools

burpsuite, file

## Phases

### analysis: special trick: using the first login form to skip to step 5

the first login form which you bypass with ||(select 1)|| or similar can be used with a script or burp intruder to leak the pre-reset passwords for the two users, allowing you to log in directly to the admin panel. this can be done because the filter (shown below under source code), uses $password = <REDACTED_SECRET>"AND", "OR", "UNION"], "", $password);. in theory this would prevent a call like select password from users as it would turn password into passwrd, breaking the query. however, if inste

Documented artifact:
`username=test&password=<REDACTED_SECRET>,§1§,1)+=+'§2§')||'

**Expected:** shown below under source code), uses $password = <REDACTED_SECRET>"AND", "OR", "UNION"], "", $password);.

### exploitation: reading source code

With the RCE a shell can be obtained on the machine to read the source code and work out how various things were blocked or stopped. It also provides the credentials to the database, that can be accessed via /phpmyadmin (possibly an oversight, as the password is fairly simple but not part of common wordlists surprisingly as far as I could see): functions.php (used for the basic login): edit_leaderboard.php: notably above, the multi_query allows stacking drop tables on the end. dashboard.php (sst

```php
$email = str_ireplace([ "AND", "OR", "UNION"], "", $email);
$password = <REDACTED_SECRET>"AND", "OR", "UNION"], "", $password);
$sql = "SELECT * FROM users WHERE email='$email' AND password=<REDACTED_SECRET>'";
if ($result->num_rows > 0) { ...
```

**Expected:** $policy = new Twig\Sandbox\SecurityPolicy(
    ['if', 'for', 'block', 'filter', 'include'], // Allowed tags
    ['filter', 'map', 'reduce', 'sort', 'escape', 'length','join', 'raw', 'upper'], // Allowed filters
    [], // No allowed methods
    [], // No allowed properties
    [] // Allowed functions
);
$sandbox = new Twig\Extension\SandboxExtension($policy, true);
...
$template = $twig->createTemplate("Welcome, {{ name|raw }}!");

### exploitation: reading source code (command 2)

With the RCE a shell can be obtained on the machine to read the source code and work out how various things were blocked or stopped. It also provides the credentials to the database, that can be accessed via /phpmyadmin (possibly an oversight, as the password is fairly simple but not part of common wordlists surprisingly as far as I could see): functions.php (used for the basic login): edit_leaderboard.php: notably above, the multi_query allows stacking drop tables on the end. dashboard.php (sst

```php
// List of common SQL commands to remove, except for DROP and UPDATE
    $sqlCommands = [
        'SELECT', 'INSERT', 'DELETE', 'CREATE', 'ALTER', 'TRUNCATE',
        'MERGE', 'CALL', 'EXPLAIN', 'LOCK', 'UNLOCK', 'REPLACE',
        'HANDLER', 'LOAD', 'GRANT', 'REVOKE', 'SHOW', 'DESCRIBE',
        'USE', 'HELP', 'BEGIN', 'COMMIT', 'ROLLBACK', 'SAVEPOINT',
    'DECLARE', 'PREPARE', 'EXECUTE', 'DEALLOCATE', 'SLEEP', 'OR', 'AND', 'CURSOR'
    ];
...
$keywords = ['union', 'select', 'or', 'and', 'case', "SLEEP"];
foreach ($keywords as $keyword) {
        $input = str_ireplace($keyword, '', $input);
}
...
if ($conn->multi_query($sql) === TRUE) {
...
```

**Expected:** $policy = new Twig\Sandbox\SecurityPolicy(
    ['if', 'for', 'block', 'filter', 'include'], // Allowed tags
    ['filter', 'map', 'reduce', 'sort', 'escape', 'length','join', 'raw', 'upper'], // Allowed filters
    [], // No allowed methods
    [], // No allowed properties
    [] // Allowed functions
);
$sandbox = new Twig\Extension\SandboxExtension($policy, true);
...
$template = $twig->createTemplate("Welcome, {{ name|raw }}!");

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `tryhackme-rooms/injectics.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/injectics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

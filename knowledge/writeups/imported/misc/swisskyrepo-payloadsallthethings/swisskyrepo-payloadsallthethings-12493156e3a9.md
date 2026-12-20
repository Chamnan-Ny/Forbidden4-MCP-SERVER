# Regular Expression

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3D7F591659B6130`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: Regular Expression/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Regular%20Expression/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

Tools Methodology Evil Regex Backtrack Limit References

## Concept

Tools Methodology Evil Regex Backtrack Limit References

## Objective

Reproduce the documented solution for Regular Expression and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Evil Regex
- Backtrack Limit
- Backtrack Limit (command 2)
- Backtrack Limit (command 3)

## Tools

strings

## Phases

### analysis: Evil Regex

Evil Regex contains: Grouping with repetition Inside the repeated group: Repetition Alternation with overlapping Examples: (a+)+ ([a-zA-Z]+)* (a|aa)+ (a|a?)+ (.*a){x} for x \> 10 These regular expressions can be exploited with aaaaaaaaaaaaaaaaaaaaaaaa! (20 'a's followed by a '!'). For this input, the regex engine will try all possible ways to group the a characters before realizing that the match ultimately fails because of the !. This results in an explosion of backtracking attempts.

```bash
aaaaaaaaaaaaaaaaaaaa!
```

### analysis: Backtrack Limit

Backtracking in regular expressions occurs when the regex engine tries to match a pattern and encounters a mismatch. The engine then backtracks to the previous matching position and tries an alternative path to find a match. This process can be repeated many times, especially with complex patterns and large input strings. PHP PCRE configuration options: Sometimes it is possible to force the regex to exceed more than 100 000 recursions which will cause a ReDOS and make preg_match returning false:

```php
$pattern = '/(a+)+$/';
$subject = str_repeat('a', 1000) . 'b';

if (preg_match($pattern, $subject)) {
    echo "Match found";
} else {
    echo "No match";
}
```

**Expected:** returning false: Real-Word case: Adminer SQLite RCE: Adminer used a regular expression to prevent SQLite queries beginning with ATTACH: The check treated both 0 (no match) and false (regular expression evaluation failure) as an allowed query.

### analysis: Backtrack Limit (command 2)

Backtracking in regular expressions occurs when the regex engine tries to match a pattern and encounters a mismatch. The engine then backtracks to the previous matching position and tries an alternative path to find a match. This process can be repeated many times, especially with complex patterns and large input strings. PHP PCRE configuration options: Sometimes it is possible to force the regex to exceed more than 100 000 recursions which will cause a ReDOS and make preg_match returning false:

```php
$pattern = "~^(?:\\s|/\\*[\s\S]*?\\*/|(?:#|--)[^\n]*\n?|--\r?\n)*+ATTACH\\b~i";
if(preg_match($pattern, $query, $match)){
 die('error');
}
```

**Expected:** returning false: Real-Word case: Adminer SQLite RCE: Adminer used a regular expression to prevent SQLite queries beginning with ATTACH: The check treated both 0 (no match) and false (regular expression evaluation failure) as an allowed query.

### analysis: Backtrack Limit (command 3)

Backtracking in regular expressions occurs when the regex engine tries to match a pattern and encounters a mismatch. The engine then backtracks to the previous matching position and tries an alternative path to find a match. This process can be repeated many times, especially with complex patterns and large input strings. PHP PCRE configuration options: Sometimes it is possible to force the regex to exceed more than 100 000 recursions which will cause a ReDOS and make preg_match returning false:

```php
');
SQL;

echo str_repeat("--\n", 350000) . $payload;
```

**Expected:** returning false: Real-Word case: Adminer SQLite RCE: Adminer used a regular expression to prevent SQLite queries beginning with ATTACH: The check treated both 0 (no match) and false (regular expression evaluation failure) as an allowed query.

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `Regular Expression/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Regular%20Expression/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

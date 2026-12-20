# Type Juggling

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F7FB7BE80114407`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: Type Juggling/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Type%20Juggling/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Loose Comparison True Statements NULL Statements Loose Comparison Magic Hashes Methodology Labs References

## Concept

Loose Comparison True Statements NULL Statements Loose Comparison Magic Hashes Methodology Labs References

## Objective

Reproduce the documented solution for Type Juggling and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Magic Hashes
- Methodology

## Tools

python, docker

## Phases

### analysis: Magic Hashes

Magic hashes arise due to a quirk in PHP's type juggling, when comparing string hashes to integers. If a string hash starts with "0e" followed by only numbers, PHP interprets this as scientific notation and the hash is treated as a float in comparison operations.

### analysis: Methodology

The vulnerability in the following code lies in the use of a loose comparison (!=) to validate the $cookie['hmac'] against the calculated $hash. In this case, if an attacker can control the $cookie['hmac'] value and set it to a string like "0", and somehow manipulate the hash_hmac function to return a hash that starts with "0e" followed only by numbers (which is interpreted as zero), the condition $cookie['hmac'] != $hash would evaluate to false, effectively bypassing the HMAC check. We have con

```php
function validate_cookie($cookie,$key){
 $hash = hash_hmac('md5', $cookie['username'] . '|' . $cookie['expiration'], $key);
 if($cookie['hmac'] != $hash){ // loose comparison
  return false;
  
 }
 else{
  echo "Well done";
 }
}
```

**Expected:** return a hash that starts with "0e" followed only by numbers (which is interpreted as zero), the condition $cookie['hmac'] != $hash would evaluate to false, effectively bypassing the HMAC check.

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `Type Juggling/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Type%20Juggling/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

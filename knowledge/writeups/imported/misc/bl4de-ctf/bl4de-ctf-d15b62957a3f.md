# Prudential

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-528478A2AAA3CB05`
> Repository: bl4de/ctf
> Original path: 2015/BostonKeyPartyCTF_2015/Prudential.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2015/BostonKeyPartyCTF_2015/Prudential.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2015
**Difficulty:** 

## Description

Because there's no option to find two different strings which will generate equals SHA1 IDs (although theoretically it is possible), we have to find other way to pass login validation. If we "break" types of parameters passed to script, condition is not executed and 'Flag' displays: Note: This is sample error output from local script: Warning: sha1() expects parameter 1 to be string, array given in (...)ctf/BKPCTF2015/test.php on line 14 Warning: sha1() expects parameter 1 to be string, array given in (...)ctf/BKPCTF2015/test.php on line 14 Flag:

## Concept

Because there's no option to find two different strings which will generate equals SHA1 IDs (although theoretically it is possible), we have to find other way to pass login validation. If we "break" types of parameters passed to script, condition is not executed and 'Flag' displays: Note: This is sample error output from local script: Warning: sha1() expects parameter 1 to be string, array given in (...)ctf/BKPCTF2015/test.php on line 14 Warning: sha1() expects parameter 1 to be string, array given in (...)ctf/BKPCTF2015/test.php on line 14 Flag:

## Objective

Reproduce the documented solution for Prudential and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Source code
- Solution

## Tools

strings

## Phases

### exploitation: Source code

Perform the documented Source code step.

Documented artifact:

	level1
    

Invalid password.';
}
?>

	
		Level 1

### exploitation: Solution

Because there's no option to find two different strings which will generate equals SHA1 IDs (although theoretically it is possible), we have to find other way to pass login validation. If we "break" types of parameters passed to script, condition is not executed and 'Flag' displays: Note: This is sample error output from local script: Warning: sha1() expects parameter 1 to be string, array given in (...)ctf/BKPCTF2015/test.php on line 14 Warning: sha1() expects parameter 1 to be string, array gi

Documented artifact:
http://{target_ip}:8001/?name[]=a&password[]=b

**Expected:** output from local script: Warning: sha1() expects parameter 1 to be string, array given in (.

## Source

- Repository: `bl4de/ctf`
- Path: `2015/BostonKeyPartyCTF_2015/Prudential.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2015/BostonKeyPartyCTF_2015/Prudential.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

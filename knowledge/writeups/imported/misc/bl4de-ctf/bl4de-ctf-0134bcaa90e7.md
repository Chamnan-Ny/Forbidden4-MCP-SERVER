# Northeastern Univ.

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-29A358542EB5E736`
> Repository: bl4de/ctf
> Original path: 2015/BostonKeyPartyCTF_2015/NorthEasternUniv.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2015/BostonKeyPartyCTF_2015/NorthEasternUniv.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2015
**Difficulty:** 

## Description

If you are Wizard, you can simply guess the password :) Because I'm not, I've passed password $_GET varialble as array and strcmp() failed and returned false ( false == 0 is 'true', so we can see the flag)

## Concept

If you are Wizard, you can simply guess the password :) Because I'm not, I've passed password $_GET varialble as array and strcmp() failed and returned false ( false == 0 is 'true', so we can see the flag)

## Objective

Reproduce the documented solution for Northeastern Univ. and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Source code
- Solution

## Phases

### exploitation: Source code

Perform the documented Source code step.

Documented artifact:

	level3
    

Invalid password.';
}
?>

        
                Level 3

### exploitation: Solution

If you are Wizard, you can simply guess the password :) Because I'm not, I've passed password $_GET varialble as array and strcmp() failed and returned false ( false == 0 is 'true', so we can see the flag)

Documented artifact:
http://{target_ip}:8003/?password[]=aaa

## Source

- Repository: `bl4de/ctf`
- Path: `2015/BostonKeyPartyCTF_2015/NorthEasternUniv.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2015/BostonKeyPartyCTF_2015/NorthEasternUniv.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

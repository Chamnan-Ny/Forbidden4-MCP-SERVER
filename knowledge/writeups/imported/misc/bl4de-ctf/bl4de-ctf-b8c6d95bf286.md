# Symphony

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F55CF297B4F9335`
> Repository: bl4de/ctf
> Original path: 2015/BostonKeyPartyCTF_2015/Symphony.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2015/BostonKeyPartyCTF_2015/Symphony.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2015
**Difficulty:** 

## Description

We have to pass 3-digit number, but bigger than 999 :) Tricky. But notice that is_numeric() allows exponential numbers (see )http://php.net/manual/en/function.is-numeric.php): http://{target_ip}:8002/?password=4e3

## Concept

We have to pass 3-digit number, but bigger than 999 :) Tricky. But notice that is_numeric() allows exponential numbers (see )http://php.net/manual/en/function.is-numeric.php): http://{target_ip}:8002/?password=4e3

## Objective

Reproduce the documented solution for Symphony and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Source code

## Phases

### exploitation: Source code

Perform the documented Source code step.

Documented artifact:

	level2
    

 999)
				die('Flag: '.$flag);
			else
				print 'Too little';
		} else
				print 'Too long';
	} else
		print 'Password is not numeric';
}
?>

        
                Level 2

## Source

- Repository: `bl4de/ctf`
- Path: `2015/BostonKeyPartyCTF_2015/Symphony.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2015/BostonKeyPartyCTF_2015/Symphony.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

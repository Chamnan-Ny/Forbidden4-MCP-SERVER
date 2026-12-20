# 35C3 CTF 2018

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED2A48DE9CD0A036`
> Repository: yuawn/CTF
> Original path: 2018/35C3/jungle/README.md
> Source: https://github.com/yuawn/CTF/blob/21b4244cdae98033b943bbee8c69674510fa7a99/2018/35C3/jungle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2018
**Difficulty:** 

## Description

There is many stack-based-like operation and some methods can do something like branch. ncat {target_ip} 1 35C3_The_chef_gives_you_his_compliments

## Concept

There is many stack-based-like operation and some methods can do something like branch. ncat {target_ip} 1 35C3_The_chef_gives_you_his_compliments

## Objective

Reproduce the documented solution for 35C3 CTF 2018 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- juggle
- juggle (command 2)

## Phases

### analysis: juggle

There is many stack-based-like operation and some methods can do something like branch. ncat {target_ip} 1 35C3_The_chef_gives_you_his_compliments

Documented artifact:
show        
+           
-           
*           
/           

push        0
del         
copy        
insert      
cmp arg     
cmp cheif   
branch      

dec cheif   
flag

### analysis: juggle (command 2)

There is many stack-based-like operation and some methods can do something like branch. ncat {target_ip} 1 35C3_The_chef_gives_you_his_compliments

Documented artifact:

    
        0 
        4294967296 
    

    
        1
         

        1 
         

         

        -2

          -2 -->

        1
        2
         

         

        1
         

        1 
         

         

        1
        2

## Source

- Repository: `yuawn/CTF`
- Path: `2018/35C3/jungle/README.md`
- Commit: `21b4244cdae98033b943bbee8c69674510fa7a99`
- URL: https://github.com/yuawn/CTF/blob/21b4244cdae98033b943bbee8c69674510fa7a99/2018/35C3/jungle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

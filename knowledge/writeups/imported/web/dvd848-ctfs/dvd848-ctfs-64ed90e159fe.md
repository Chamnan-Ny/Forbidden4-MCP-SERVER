# Resume.yml

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-87B92F355B405A1B`
> Repository: Dvd848/CTFs
> Original path: 2020_AppSec-IL/Resume.yml.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_AppSec-IL/Resume.yml.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2020 AppSec IL
**Difficulty:** 

## Description

Writing your resume on word is for rookies. Real programmers use yaml. I hope I don't have any bugs

## Concept

Writing your resume on word is for rookies. Real programmers use yaml. I hope I don't have any bugs

## Objective

Reproduce the documented solution for Resume.yml and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python

## Phases

### exploitation: Solution

As the name suggests, the attached website allowed entering a resume formatted in YAML and submitting it to a service which translates it to HTML. For example, the following YAML structure: Got translated (more or less) to the following HTML structure: The obvious next step is to try and understand how to execute code via YAML. A search suggests PyYAML, with syntax such as: We can try: Which just sets the name to 0 (the process return address). A better choice is: which sets the name to "b'flag\

Documented artifact:
profile:
    name: Sebastian Hanula
    label: Software engineer
    email: sebastian.hanula@gmail.com
    phone: +48 693 320 358
    birth: 10-02-1983
    address: Myślenice, Poland

**Expected:** return address).

### exploitation: Solution (command 2)

As the name suggests, the attached website allowed entering a resume formatted in YAML and submitting it to a service which translates it to HTML. For example, the following YAML structure: Got translated (more or less) to the following HTML structure: The obvious next step is to try and understand how to execute code via YAML. A search suggests PyYAML, with syntax such as: We can try: Which just sets the name to 0 (the process return address). A better choice is: which sets the name to "b'flag\

Documented artifact:

    
        Sebastian Hanula
        Software engineer
    

    
        
            Address:
            Myślenice, Poland

            Phone:
            +48 693 320 358

            Email:
            
                
                    sebastian.hanula@gmail.com

**Expected:** return address).

### exploitation: Solution (command 3)

As the name suggests, the attached website allowed entering a resume formatted in YAML and submitting it to a service which translates it to HTML. For example, the following YAML structure: Got translated (more or less) to the following HTML structure: The obvious next step is to try and understand how to execute code via YAML. A search suggests PyYAML, with syntax such as: We can try: Which just sets the name to 0 (the process return address). A better choice is: which sets the name to "b'flag\

Documented artifact:
profile:
    name: !!python/object/apply:os.system ["ls"]

**Expected:** return address).

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_AppSec-IL/Resume.yml.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_AppSec-IL/Resume.yml.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

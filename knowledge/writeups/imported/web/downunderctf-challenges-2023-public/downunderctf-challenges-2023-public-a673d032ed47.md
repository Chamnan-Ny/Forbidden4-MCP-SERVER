# grades grades grades

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9ACC4CC4A2092FC2`
> Repository: downunderctf/Challenges_2023_Public
> Original path: web/grades-grades-grades/README.md
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/web/grades-grades-grades/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

grades_grades_grades ============ Category: web Difficulty: easy Author: donfran Ports Open: 5000 Sign up and see those grades :D! How well did you do this year's subject? Author: donfran

## Concept

grades_grades_grades ============ Category: web Difficulty: easy Author: donfran Ports Open: 5000 Sign up and see those grades :D! How well did you do this year's subject? Author: donfran

## Objective

Reproduce the documented solution for grades grades grades and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Navigate to /signup Enter in your student_number, student_email and password Notice that JWT is created for your session and it follows the form parameters Observe in the JWT that there is a value called is_teacher Sign out and sign up for a new account Once submitted intercept the request and add in the extra parameter and value in the request body of: is_teacher=whatever Notice you now have "Grading_Tool" in the navbar Click on it and get the flag :D

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `web/grades-grades-grades/README.md`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/web/grades-grades-grades/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

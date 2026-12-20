# Mental Math

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB5BC4C1F56F4B0F`
> Repository: apoirrier/CTFs-writeups
> Original path: TAMUCTF2020/Web/MentalMath.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TAMUCTF2020/Web/MentalMath.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** TAMUCTF 2020
**Difficulty:** 

## Description

My first web app, check it out! http://mentalmath.tamuctf.com Hint: I don't believe in giving prizes for solving questions, no matter how many!

## Concept

Reproduce the documented solution for Mental Math and recover the flag.

## Objective

Reproduce the documented solution for Mental Math and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)

## Tools

python, file

## Phases

### exploitation: Solution

The website is a simple webapp where simple math challenges are given. We may answer them by typing the response in the corresponding field, and when the answer is correct, the problem changes. Using the inspector (on Chrome: Right click -> Inspect), we can see the source code of the page. We can see the simple javascript which sends our answers to the backend: it makes an API call to the endpoint /ajax/new_problem, POSTing the current problem and the answer as data. The backend verifies the cha

Documented artifact:

  
    

    mEnTaL MaTh
    
    

    

    
  

  
     
    
      

    
    

  Sharpen your mind!

  Go back

  function submitProblem() {
    $.post("/ajax/new_problem", {'problem': $("#problem").html(), 'answer': $('#answer').val()}, function ( data ) {

**Expected:** gives us a server error response (error 500).

### exploitation: Solution (command 2)

The website is a simple webapp where simple math challenges are given. We may answer them by typing the response in the corresponding field, and when the answer is correct, the problem changes. Using the inspector (on Chrome: Right click -> Inspect), we can see the source code of the page. We can see the simple javascript which sends our answers to the backend: it makes an API call to the endpoint /ajax/new_problem, POSTing the current problem and the answer as data. The backend verifies the cha

```python
{
  problem: 'ord(open("flag.txt","r").read()[0])',
  answer: 103
}
```

**Expected:** gives us a server error response (error 500).

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TAMUCTF2020/Web/MentalMath.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TAMUCTF2020/Web/MentalMath.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

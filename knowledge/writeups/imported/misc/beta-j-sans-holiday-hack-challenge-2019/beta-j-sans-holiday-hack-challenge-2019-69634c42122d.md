# keypad crack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F00DD5A3D46E7B0`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2019
> Original path: code/keypad_crack.py
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2019/blob/7188fcab17504fa1804109801817989afc90a542/code/keypad_crack.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2019
**Difficulty:** 

## Description

############################################################################# # SANS Holiday Hack Challenge 2019 # # JAMES BALDACCHINO - 26-DEC-2019 # # Frosty Keypad Challenge # Find 4 digit combinations that are prime using 1,3 and 7 # One of the digits is repeated once ############################################################################# Check if a given number is prime or not #print (candidate," is divisible by ",x); Check whether a given number has repeated digits and how many times they are repeated

## Concept

############################################################################# # SANS Holiday Hack Challenge 2019 # # JAMES BALDACCHINO - 26-DEC-2019 # # Frosty Keypad Challenge # Find 4 digit combinations that are prime using 1,3 and 7 # One of the digits is repeated once ############################################################################# Check if a given number is prime or not #print (candidate," is divisible by ",x); Check whether a given number has repeated digits and how many times they are repeated

## Objective

Use the documented keypad crack script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- keypad crack
- miscellaneous

## Phases

### analysis: Review the documented script

############################################################################# # SANS Holiday Hack Challenge 2019 # # JAMES BALDACCHINO - 26-DEC-2019 # # Frosty Keypad Challenge # Find 4 digit combinations that are prime using 1,3 and 7 # One of the digits is repeated once ############################################################################# Check if a given number is prime or not #print (candidate," is divisible by ",x); Check whether a given number has repeated digits and how many times they are repeated

**Expected:** The script's inputs and assumptions match the target.

### exploitation: keypad crack

Run the documented keypad crack script with challenge-specific values.

```python
##############################################################################
## SANS Holiday Hack Challenge 2019
##
## JAMES BALDACCHINO - 26-DEC-2019
##
## Frosty Keypad Challenge
## Find 4 digit combinations that are prime using 1,3 and 7
## One of the digits is repeated once
##############################################################################

digits=set('137');  #these are the allowed digits based on the frost on the keypad
num=0;
x=0;

#Check if a given number is prime or not
def check_if_prime(candidate):
  test=0
  for x in range (2,candidate):
    if (candidate % x)==0:
      #print (candidate," is divisible by ",x);
      test= 1;  
  if test==1:
    return 0;
  if test==0:
    return 1;

# Check whether a given number has repeated digits and how many times they are repeated
def repeated_digits(x):
  count=0;
  checkstring=str(x);
  for el in digits:
    count=checkstring.count(el);
    if count>1:
      return count;

for num in range(1137,7731):  #smallest possible number using the available digits and within the pin constraints is 1137, while the largest is 7731
  if check_if_prime(num)==1: #If the combination is prime..
    if all((d in digits) for d in str(num)) and len(str(num))==4:   #and the combination is only composed of 1,3 and 7 and is 4 digits long...
      if repeated_digits(num)<3:  #and has no digits repeated more than twice
      x=x+1
      print(x,".  ",num, "is a PRIME candidate");
  num = num +1;
print("\n\nThere are ",x," possible valid combinations.");
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2019`
- Path: `code/keypad_crack.py`
- Commit: `7188fcab17504fa1804109801817989afc90a542`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2019/blob/7188fcab17504fa1804109801817989afc90a542/code/keypad_crack.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

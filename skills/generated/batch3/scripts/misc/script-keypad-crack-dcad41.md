---
id: script-keypad-crack-dcad41
name: keypad crack
description: ############################################################################# # SANS Holiday Hack Challenge 2019 # # JAMES BALDACCHINO - 26-DEC-2019 # # Frosty Keypad Challenge # Find 4 digit combinations that are prime using 1,3 and 7 # One of the digits is repeated once ############################################################################# Check if a given number is prime or not #print (candidate," is divisible by ",x); Check whether a given number has repeated digits and how many times they are repeated
category: misc
triggers: [keypad crack, miscellaneous, keypad, crack]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2019-69634c42122d
source_type: script
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# keypad crack

> Converted from a script record. **Reference only:** this is
> challenge-specific exploit or analysis code. Keep `auto: false`
> and `trusted: false` unless it is reviewed and tested against a
> fixture.

**Source:** `beta-j-sans-holiday-hack-challenge-2019-69634c42122d.json` (`TECH-7F00DD5A3D46E7B0`)
**Source validation:** `imported`

## When to use

- keypad crack
- miscellaneous

## Steps

### 1. Review the documented script

############################################################################# # SANS Holiday Hack Challenge 2019 # # JAMES BALDACCHINO - 26-DEC-2019 # # Frosty Keypad Challenge # Find 4 digit combinations that are prime using 1,3 and 7 # One of the digits is repeated once ############################################################################# Check if a given number is prime or not #print (candidate," is divisible by ",x); Check whether a given number has repeated digits and how many times they are repeated

**Expected:** The script's inputs and assumptions match the target.

### 2. keypad crack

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

## Placeholders to review

`SANS`, `JAMES`, `BALDACCHINO`, `DEC`, `PRIME`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

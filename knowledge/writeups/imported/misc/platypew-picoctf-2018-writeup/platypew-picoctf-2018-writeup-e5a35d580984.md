# solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CBA96CFDECBFEA51`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: General Skills/script me/solution/solve.py
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/script%20me/solution/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

!/usr/bin/python Author: plusline (https://github.com/plusline) Modified by: PlatyPew

## Concept

!/usr/bin/python Author: plusline (https://github.com/plusline) Modified by: PlatyPew

## Objective

Use the documented solution script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solution
- miscellaneous
- Python

## Tools

python, pwntools

## Phases

### analysis: Review the documented script

!/usr/bin/python Author: plusline (https://github.com/plusline) Modified by: PlatyPew

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solution

Run the documented solution script with challenge-specific values.

```python
#!/usr/bin/python
# Author: plusline (https://github.com/plusline)
# Modified by: PlatyPew

import re
from pwn import *

def solve(problem):
    problem = problem.split(' + ')

    num = []

    for one in problem:
        count = 0
        max_c = 0

        for i in range(len(one)):
            if one[i] == '(':
                count += 1
            elif one[i] == ')':
                count -= 1
            max_c = max(max_c, count)
        num = num + [max_c]

    def combine(str1, str2, num1, num2):
        if num1  num2:
            return str1[0:-1] + str2 + ')'
        elif num1 == num2:
            return str1+str2

    ans = problem[0]
    num_total = num[0]
    for i in range(1, len(problem), 1):
        ans = combine(ans, problem[i], num_total, num[i])
        num_total = max(num_total, num[i])

    return ans

def main():
    s = remote('2018shell.picoctf.com', 7866)
    for i in range(14):
        s.recvline()

    problem = s.recvline().strip()
    log.info('QUESTION: {}'.format(problem))
    ans = solve(problem.split('=')[0].strip())
    log.info('ANSWER: {}'.format(ans))
    s.sendline(ans)
    print

    for qns in range(4):
        for i in range(4):
            s.recvline()
        problem = s.recvline().strip()
        log.info('QUESTION: {}'.format(problem))
        ans = solve(problem.split('=')[0].strip())
        log.info('ANSWER: {}'.format(ans))
        s.sendline(ans)
        print

    for i in range(3):
        s.recvline()
    flag = s.recvline().strip()
    log.success('Flag: ' + re.findall(r'(picoCTF\{.+\})', flag)[0])

if __name__ == '__main__':
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `General Skills/script me/solution/solve.py`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/script%20me/solution/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Co-Program

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E508C9FF1952161`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/Henry-ZHR/Co-Program.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/Henry-ZHR/Co-Program.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

第二问的 flag 告诉我们有个东西叫 cvc5，发现好像可以用来做这问。 本来想说出题人是不是放错 flag 了，然后发现直接用 cvc5 不太行，只有 50%～60% 能做出来，不知道是不是我写假了。 然后找到了 Satisfiability modulo theories - Wikipedia，试了好几个，发现 z3 还可以，写了个脚本，人工多线程跑了不到半个小时就出来了。 （赛后才知道有 Python 库可以用，不用 system……）

## Concept

第二问的 flag 告诉我们有个东西叫 cvc5，发现好像可以用来做这问。 本来想说出题人是不是放错 flag 了，然后发现直接用 cvc5 不太行，只有 50%～60% 能做出来，不知道是不是我写假了。 然后找到了 Satisfiability modulo theories - Wikipedia，试了好几个，发现 z3 还可以，写了个脚本，人工多线程跑了不到半个小时就出来了。 （赛后才知道有 Python 库可以用，不用 system……）

## Objective

Reproduce the documented solution for Co-Program and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Co-UnitTest
- Co-Login

## Tools

python, file, z3

## Phases

### analysis: Co-UnitTest

给了 if 和 =，直接二进制凑常数就行。

```python
from time import sleep
from sys import stderr

def f(n: int) -> str:
    if n == 0:
        return '(x-x)'
    if n == 1:
        return '(x/x)'
    if n == 2:
        return '(x/x+x/x)'
    if n % 2 == 0:
        return f'({f(n // 2)}*{f(2)})'
    return f'({f(n // 2)}*{f(2)}+{f(1)})'

def solve(a) -> str:
    if len(a) == 1:
        return f(a[0][2])
    return f'if(x={f(a[0][0])},{f(a[0][2])},{solve(a[1:])})'

def work():
    sleep(10)
    s = []
    for _ in range(5):
        st = input()
        while st.find("x=") == -1:
            print(st, file=stderr)
            st = input()
        t = list(map(int, st.replace('x=', '').replace(', y=', ' ').replace(', ans=', ' ').split()))
        s.append(t)
    print(solve(s))

print('')
while True:
    work()
```

### analysis: Co-Login

第二问的 flag 告诉我们有个东西叫 cvc5，发现好像可以用来做这问。 本来想说出题人是不是放错 flag 了，然后发现直接用 cvc5 不太行，只有 50%～60% 能做出来，不知道是不是我写假了。 然后找到了 Satisfiability modulo theories - Wikipedia，试了好几个，发现 z3 还可以，写了个脚本，人工多线程跑了不到半个小时就出来了。 （赛后才知道有 Python 库可以用，不用 system……）

```python
from os import system
from random import randint
from re import sub
from sys import stderr

class Expr:
    s = ''

    def __init__(self, s) -> None:
        if s is int and s ')
print(input(), file=stderr)

pattern = '''(set-logic ALL)
(set-option :produce-models true)

(
    define-fun m ((x Int)) Int
    (mod x 68719476736)
)

(
    define-fun add ((a Int) (b Int)) Int
    (m (+ a b))
)

(
    define-fun minus ((a Int) (b Int)) Int
    (m (- (+ a 68719476736) b))
)

(
    define-fun mul ((a Int) (b Int)) Int
    (m (* a b))
)

(
    define-fun divv ((a Int) (b Int)) Int
    (ite (= b 0) 68719476735 (div a b))
)

(
    define-fun modd ((a Int) (b Int)) Int
    (ite (= b 0) a (mod a b))
)

(declare-fun x () Int)
(declare-fun y () Int)
(declare-fun z () Int)
(declare-fun i () Int)
(declare-fun j () Int)
(declare-fun k () Int)
(assert (>= x 0))
(assert (= y 0))
(assert (= z 0))
(assert (= i 0))
(assert (= j 0))
(assert (= k 0))
(assert ( cvc-out.{id}.txt') != 0:
    # if system('./cvc5-Linux --lang smt2 --tlimit 3000 cvc-in.txt > cvc-out.txt') != 0:
    if system(f'z3 -T:3 cvc-in.{id}.txt > cvc-out.{id}.txt') != 0:
        print('timeout', file=stderr)
        print()
        continue
    with open(f'cvc-out.{id}.txt') as f:
        results = f.read().split('\n')
        if results[0] == 'sat':
            lis = []
            assert (len(results) == 8)
            dic = ['i', 'j', 'k', 'x', 'y', 'z']
            for c in dic:
                if rawinput.find(c) != -1:
                    lis.append(f'{c}={results[dic.index(c)+1].replace(f"(({c} ","").replace("))","")}')
            print(' '.join(lis))
        else:
            print(results[0], file=stderr)
            print()
print(input(), file=stderr)
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/Henry-ZHR/Co-Program.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/Henry-ZHR/Co-Program.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

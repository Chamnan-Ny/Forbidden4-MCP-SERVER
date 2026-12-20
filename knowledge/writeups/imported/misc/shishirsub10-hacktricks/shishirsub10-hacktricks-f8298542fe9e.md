# Basic Python

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-45E684B9C0AE40B7`
> Repository: shishirsub10/hacktricks
> Original path: generic-methodologies-and-resources/python/basic-python.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/python/basic-python.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

list(xrange()) == range() --> In python3 range is the xrange of python2 (it is not a list but a generator)\ The difference between a Tuple and a List is that the position of a value in a tuple gives it meaning but the lists are just ordered values. Tuples have structures but lists have an order.

## Concept

list(xrange()) == range() --> In python3 range is the xrange of python2 (it is not a list but a generator)\ The difference between a Tuple and a List is that the position of a value in a tuple gives it meaning but the lists are just ordered values. Tuples have structures but lists have an order.

## Objective

Reproduce the documented solution for Basic Python and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Main operations
- Classes
- map, zip, filter, lambda, sorted and one-liners
- Assert()

## Tools

python

## Phases

### analysis: Main operations

To raise a number you use: 3\*\*2 (not 3^2)\ If you do 2/3 it returns 1 because you are dividing two ints (integers). If you want decimals you should divide floats (2.0/3.0).\ i >= j\ i <= j\ i == j\ i != j\ a and b\ a or b\ not a\ float(a)\ int(a)\ str(d)\ ord("A") = 65\ chr(65) = 'A'\ hex(100) = '0x64'\ hex(100)\[2:] = '64'\ isinstance(1, int) = True\ "a b".split(" ") = \['a', 'b']\ " ".join(\['a', 'b']) = "a b"\ "abcdef".startswith("ab") = True\ "abcdef".contains("abc") = True\ "abc\n".strip(

Documented artifact:
if a:
    #somethig
elif b:
    #something
else:
    #something

while(a):
    #comething

for i in range(0,100):
    #something from 0 to 99

for letter in "hola":
    #something with a letter in "hola"

**Expected:** returns 1 because you are dividing two ints (integers).

### analysis: Classes

The method in \_\_It\_\_ will be the one used by sort to compare if an object of this class is bigger than other

```python
class Person(name):
	def __init__(self,name):
		self.name= name
		self.lastName = name.split(‘ ‘)[-1]
		self.birthday = None
 	def __It__(self, other):
		if self.lastName == other.lastName:
			return self.name  Accedemos al atributo de la clase
		MITPerson.nextIdNum += 1 #Attribute of the class +1

	def __it__(self, other):
		return self.idNum < other.idNum
```

### analysis: map, zip, filter, lambda, sorted and one-liners

Map is like: \[f(x) for x in iterable] --> map(tutple,\[a,b]) = \[(1,2,3),(4,5)]\ m = map(lambda x: x % 3 == 0, \[1, 2, 3, 4, 5, 6, 7, 8, 9]) --> \[False, False, True, False, False, True, False, False, True] zip stops when the shorter of foo or bar stops: Lambda is used to define a function\ (lambda x,y: x+y)(5,3) = 8 --> Use lambda as simple function\ sorted(range(-5,6), key=lambda x: x\*\* 2) = \[0, -1, 1, -2, 2, -3, 3, -4, 4, -5, 5] --> Use lambda to sort a list\ m = filter(lambda x: x % 3 ==

```text
def make_adder(n):
	return lambda x: x+n
plus3 = make_adder(3)
plus3(4) = 7 # 3 + 4 = 7

class Car:
	crash = lambda self: print('Boom!')
my_car = Car(); my_car.crash() = 'Boom!'
```

**Expected:** for f, b in zip(foo, bar):
    print(f, b)

### analysis: Assert()

If the condition is false the string will be printed in the screen

Documented artifact:
def avg(grades, weights):
	assert not len(grades) == 0, 'no grades data'
	assert len(grades) == 'wrong number grades'

### analysis: Generators, yield

A generator, instead of returning something, it "yields" something. When you access it, it will "return" the first value generated, then, you can access it again and it will return the next value generated. So, all the values are not generated at the same time and a lot of memory could be saved using this instead of a list with all the values. g = myGen(6) --> 6\ next(g) --> 7\ next(g) --> Error

**Expected:** def myGen(n):
	yield n
	yield n + 1

### analysis: Decorators

Decorator that size the time that a function needs to be executed (from here): If you run it, you will see something like the following: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or t

```python
from functools import wraps
import time
def timeme(func):
  @wraps(func)
  def wrapper(*args, **kwargs):
    print("Let's call our decorated function")
    start = time.time()
    result = func(*args, **kwargs)
    print('Execution time: {} seconds'.format(time.time() - start))
    return result
  return wrapper

@timeme
def decorated_func():
  print("Decorated func!")
```

**Expected:** Let's call our decorated function
Decorated func!
Execution time: 4.792213439941406e-05 seconds

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `generic-methodologies-and-resources/python/basic-python.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/python/basic-python.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

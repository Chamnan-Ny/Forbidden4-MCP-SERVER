# Hello World

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F6D7A7BC48FF35D5`
> Repository: Dvd848/CTFs
> Original path: 2019_TAMUctf/Hello_World.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Hello_World.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2019 TAMUctf
**Difficulty:** 

## Description

My first program! The source code of a cpp file was attached.

## Concept

My first program! The source code of a cpp file was attached.

## Objective

Reproduce the documented solution for Hello World and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, file

## Phases

### exploitation: Solution:

Upon first inspection, the source code seems very innocent: However, the source code itself starts at line #148 of the file, and up to that line are empty lines. Or are they? A closer inspection shows that lines 1-145 contain spaces and tabs. A visualization of this can be achieved using the following short script: Output: There's a programming language called Whitespace) that appears from time to time in CTFs. A great online IDE for this language can be found here. Pasting the whitespaces into

```c++
#include 
using namespace std;

int main()
{
	cout << "Hello, Worlds!\n";
	return 0;
}
```

**Expected:** Well sweet golly gee, that sure is a lot of whitespace!

### exploitation: Solution: (command 2)

Upon first inspection, the source code seems very innocent: However, the source code itself starts at line #148 of the file, and up to that line are empty lines. Or are they? A closer inspection shows that lines 1-145 contain spaces and tabs. A visualization of this can be achieved using the following short script: Output: There's a programming language called Whitespace) that appears from time to time in CTFs. A great online IDE for this language can be found here. Pasting the whitespaces into

```python
with open ("hello_world.cpp") as f:
    contents = f.read()
    print contents.replace(" ", "\\s").replace("\t", "\\t")
```

**Expected:** Well sweet golly gee, that sure is a lot of whitespace!

### exploitation: Solution: (command 3)

Upon first inspection, the source code seems very innocent: However, the source code itself starts at line #148 of the file, and up to that line are empty lines. Or are they? A closer inspection shows that lines 1-145 contain spaces and tabs. A visualization of this can be achieved using the following short script: Output: There's a programming language called Whitespace) that appears from time to time in CTFs. A great online IDE for this language can be found here. Pasting the whitespaces into

```text
\s\s\s\t\t\s\s\t\t\t
\s\s\s\t\t\s\t\s\s\t
\s\s\s\t\t\s\s\t\t\t
\s\s\s\t\t\s\s\t\s\t
\s\s\s\t\t\s\t\t\s\t
\s\s\s\t\t\t\t\s\t\t
\s\s\s\t\t\s\s\s\s
\s\s\s\t\t\s\t\s\s\s
\s\s\s\t\s\t\t\t\t\t
\s\s\s\t\t\s\t\t\s\t
\s\s\s\t\t\t\t\s\s\t
\s\s\s\t\s\t\t\t\t\t
\s\s\s\t\t\t\s\t\t\t
\s\s\s\t\t\s\t\s\s\s
\s\s\s\t\t\s\t\s\s
\s\s\s\t\t\t\s\t\s\s
\s\s\s\t\s\t\t\t\t\t
\s\s\s\t\t\t\s\s\t\t
\s\s\s\t\t\t\s\s\s\s
\s\s\s\t\t\s\t\s\s
\s\s\s\t\t\s\s\s\t\t
\s\s\s\t\t\s\s\s\t
\s\s\s\t\t\s\t\t\t\s
\s\s\s\t\t\s\s\t\t\t
\s\s\s\t\s\t\t\t\t\t
\s\s\s\t\t\t\t\s\s\t
\s\s\s\t\t\s\s\s\s
\s\s\s\t\t\t\s\t\s\t
\s\s\s\t\s\t\t\t\t\t
\s\s\s\t\t\s\t\s\s\s
\s\s\s\t\t\s\t\s\s
\s\s\s\t\t\t\s\t\t\s
\s\s\s\t\t\s\s\t\t
\s\s\s\t\t\t\t\t\s\t
\s\s\s\t\s\s\s\s\t
\s\s\s\t\t\s\s\t\s\t
\s\s\s\t\t\s\s\s\t\t
\s\s\s\t\t\s\s\s\s\t
\s\s\s\t\t\t\s\s\s\s
\s\s\s\t\t\t\s\s\t\t
\s\s\s\t\t\s\s\t\s\t
\s\s\s\t\t\t\s\t\s\s
\s\s\s\t\t\s\t\s\s\t
\s\s\s\t\t\s\t\s\s\s
\s\s\s\t\t\t\s\t\t\t
\s\s\s\t\s\s\s\s\s
\s\s\s\t\t\s\s\t\t\s
\s\s\s\t\t\s\t\t\t\t
\s\s\s\t\s\s\s\s\s
\s\s\s\t\t\t\s\t\s\s
\s\s\s\t\t\s\t\t\t\t
\s\s\s\t\t\s\t\t\s\s
\s\s\s\t\s\s\s\s\s
\s\s\s\t\t\s\s\s\s\t
\s\s\s\t\s\s\s\s\s
\s\s\s\t\t\t\s\s\t\t
\s\s\s\t\t\s\t\s\s\t
\s\s\s\t\s\s\s\s\s
\s\s\s\t\t\s\s\t\s\t
\s\s\s\t\t\t\s\s\t\s
\s\s\s\t\t\t\s\t\s\t
\s\s\s\t\t\t\s\s\t\t
\s\s\s\t\s\s\s\s\s
\s\s\s\t\t\t\s\t\s\s
\s\s\s\t\t\s\s\s\s\t
\s\s\s\t\t\s\t\s\s\s
\s\s\s\t\t\t\s\t\s\s
\s\s\s\t\s\s\s\s\s
\s\s\s\t\s\t\t\s\s
\s\s\s\t\t\s\s\t\s\t
\s\s\s\t\t\s\s\t\s\t
\s\s\s\t\t\s\s\t\t\t
\s\s\s\t\s\s\s\s\s
\s\s\s\t\t\t\t\s\s\t
\s\s\s\t\t\s\t\t\s\s
\s\s\s\t\t\s\t\t\s\s
\s\s\s\t\t\s\t\t\t\t
\s\s\s\t\t\s\s\t\t\t
\s\s\s\t\s\s\s\s\s
\s\s\s\t\t\t\s\t\s\s
\s\s\s\t\t\s\s\t\s\t
\s\s\s\t\t\s\s\t\s\t
\s\s\s\t\t\t\s\t\t\t
\s\s\s\t\t\t\s\s\t\t
\s\s\s\t\s\s\s\s\s
\s\s\s\t\t\s\t\t\s\s
\s\s\s\t\t\s\t\t\s\s
\s\s\s\t\t\s\s\t\s\t
\s\s\s\t\s\t\s\t\t\t
\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s\t
\s\s

#include\s
using\snamespace\sstd;

int\smain()
{
\tcout\s<<\s"Hello,\sWorlds!\n";
\treturn\s0;
}
```

**Expected:** Well sweet golly gee, that sure is a lot of whitespace!

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_TAMUctf/Hello_World.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Hello_World.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

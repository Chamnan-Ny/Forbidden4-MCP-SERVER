# HITCON CTF 2014: polyglot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E9313ACE95B6DB84`
> Repository: ctfs/write-ups-2014
> Original path: hitcon-ctf-2014/polyglot/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/polyglot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Hitcon CTF 2014
**Difficulty:** 

## Description

We start from Python2/3: To make gcc happy, we need some polyglot syntax to comment out the import statement in C. Recall that C has compiler directives that start with #, which is also a line comment in Python. Conditional compilation seems to be an ideal choice because it also acts as a block comment in C. Then we can define a macro for main so that the result is valid in Python and in C. Ruby seems more complicated at first sight, because it’s harder to only comment out either one of Ruby and Python. But remember that Python has docstring """...""", whereas Ruby has syntax like """" that evaluates to a single "". Leveraging this, we can comment out Ruby code in Python program. Oh, also re

## Concept

We start from Python2/3: To make gcc happy, we need some polyglot syntax to comment out the import statement in C. Recall that C has compiler directives that start with #, which is also a line comment in Python. Conditional compilation seems to be an ideal choice because it also acts as a block comment in C. Then we can define a macro for main so that the result is valid in Python and in C. Ruby seems more complicated at first sight, because it’s harder to only comment out either one of Ruby and Python. But remember that Python has docstring """...""", whereas Ruby has syntax like """" that evaluates to a single "". Leveraging this, we can comment out Ruby code in Python program. Oh, also re

## Objective

Reproduce the documented solution for HITCON CTF 2014: polyglot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python

## Phases

### analysis: Write-up

We start from Python2/3: To make gcc happy, we need some polyglot syntax to comment out the import statement in C. Recall that C has compiler directives that start with #, which is also a line comment in Python. Conditional compilation seems to be an ideal choice because it also acts as a block comment in C. Then we can define a macro for main so that the result is valid in Python and in C. Ruby seems more complicated at first sight, because it’s harder to only comment out either one of Ruby and

```python
import os
os.system("cat flag");
```

**Expected:** the result is valid in Python and in C.

### analysis: Write-up (command 2)

We start from Python2/3: To make gcc happy, we need some polyglot syntax to comment out the import statement in C. Recall that C has compiler directives that start with #, which is also a line comment in Python. Conditional compilation seems to be an ideal choice because it also acts as a block comment in C. Then we can define a macro for main so that the result is valid in Python and in C. Ruby seems more complicated at first sight, because it’s harder to only comment out either one of Ruby and

```c
#if 0
import os
p = os.system
#endif
#define p(s) main(){system(s);}
p("cat flag");
```

**Expected:** the result is valid in Python and in C.

### analysis: Write-up (command 3)

We start from Python2/3: To make gcc happy, we need some polyglot syntax to comment out the import statement in C. Recall that C has compiler directives that start with #, which is also a line comment in Python. Conditional compilation seems to be an ideal choice because it also acts as a block comment in C. Then we can define a macro for main so that the result is valid in Python and in C. Ruby seems more complicated at first sight, because it’s harder to only comment out either one of Ruby and

```ruby
#if 0
""""
print `cat flag`
__END__
"""
import os
p = os.system
#endif
#define p(s) main(){system(s);}
p("cat flag");
```

**Expected:** the result is valid in Python and in C.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hitcon-ctf-2014/polyglot/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/polyglot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

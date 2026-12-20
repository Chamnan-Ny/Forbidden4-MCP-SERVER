# RE3 (rev 100)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4BCA0BE9BDDB9523`
> Repository: ByteBandits/writeups
> Original path: whitehat-contest-11-2016/RE/RE3/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/whitehat-contest-11-2016/RE/RE3/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Whitehat Contest 11 2016
**Difficulty:** 

## Description

Public whitehat contest 11 2016 write-up for RE3 (rev 100).

## Concept

Reproduce the documented solution for RE3 (rev 100) and recover the flag.

## Objective

Reproduce the documented solution for RE3 (rev 100) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/3 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file digital_fortrees.exe
digital_fortrees.exe: PE32 executable (console) Intel 80386, for MS Windows
strings digital_fortrees.exe
!This program cannot be run in DOS mode.
.
.

LoadLibrary(pythondll) failed
.
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
# Embedded file name: digital_fortrees.py
import urllib2

def main():
    print "                                       /\\\n                                      /`:\\\n                                     /`'`:\\\n                                    /`'`'`:\\\n                                   /`'`'`'`:\\\n                                  /`'`'`'`'`:\\\n                                   |`'`'`'`:|\n     _ _  _  _  _                  |] ,-.  :|_  _  _  _\n    ||| || || || |                 |  |_| ||| || || || |\n    |`' `' `' `'.|                 | _'=' |`' `' `' `'.|\n    :          .:;                 |'-'   :          .:;\n     \\-..____..:/  _  _  _  _  _  _| _  _'-\\-..____..:/\n      :--------:_,' || || || || || || || `.::--------:\n      |]     .:|:.  `' `'_`' `' `' `' `'    | '-'  .:|\n      |  ,-. .[|:._     '-' ____     ___    |   ,-.'-|\n      |  | | .:|'--'_     ,'____`.  '---'   |   | |.:|\n      |  |_| .:|:.'--' ()/,| |`|`.\\()   __  |   |_|.:|\n      |  '=' .:|:.     |::_|_|_|\\|::   '--' |  _'='.:|\n      | __   .:|:.     ;||-,-,-,-,|;        | '--' .:|\n      |'--'  .:|:. _  ; ||       |:|        |      .:|\n      |      .:|:.'-':  ||       |;|     _  |]     _:|\n      |      '-|:.   ;  ||       :||    '-' |     '--|\n      |  _   .:|].  ;   ||       ;||]       |   _  .:|\n      | '-'  .:|:. :   [||      ;|||        |  '-' .:|\n  ,', ;._____.::-- ;---->'-,--,:-'<'--------;._____.::.`.\n ((  (          )_;___,' ,' ,  ; //________(          ) ))\n  `. _`--------' : -,' ' , ' '; //-       _ `--------' ,'\n       __  .--'  ;,' ,'  ,  ': //    -.._    __  _.-  -\n   `-   --    _ ;',' ,'  ,' ,;/_  -.       ---    _,\n       _,.   /-:,_,_,_,_,_,_(/:-\\   ,     ,.    _\n     -'   `-'--'-'-'-'-'-'-'-''--'-' `-'`'  `'`' `-\n"
    print 'Welcome to DIGITAL FORTRESS'
    while 1:
        print 'Be carefull with your choice: '
        print '1: Draw infinity map'
        print '2: Go through all room on your map'
        choice = '-1'
        while not choice.isdigit():
            choice = raw_input("What's your choice: ")
            if choice not in ('1', '2'):
                choice = '-1'

        choice = int(choice)
        if choice == 1:
            exec (urllib2.urlopen('http://material.wargame.whitehat.vn/contests/11/drawmap.py').read(), globals())
        elif choice == 2:
            exec (urllib2.urlopen('http://material.wargame.whitehat.vn/contests/11/letgo.py').read(), globals())

if __name__ == '__main__':
    main()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
import os

def gothrough():
    key = 1
    roomtogo = [r for r in os.listdir(os.curdir)if os.path.isdir(r)]
    for room in roomtogo:
        key *= int(room)
        os.system("start cmd /k echo Room number " + room + ": get key part")
    if (key == 1000012277050240711531267079):
        os.system("start cmd /k echo Congrats! Where did you get these key parts?")
    else:
        os.system("start cmd /k echo Nothing here! wrong key parts")

gothrough()
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** >>> from sympy import primefactors
>>> factors=primefactors(1000012277050240711531267079)
>>> import sha
>>> print sha.new(':'.join(map(str,factors))).hexdigest()
89225c98a509271436fd55c3c6aeef44fd07728a

## Source

- Repository: `ByteBandits/writeups`
- Path: `whitehat-contest-11-2016/RE/RE3/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/whitehat-contest-11-2016/RE/RE3/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# super 500

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C8A4109221823181`
> Repository: perfectblue/ctf-writeups
> Original path: 2017/csaw-hsf-2017/super-500/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/super-500/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2017
**Difficulty:** 

## Description

Let's apply some critical thinking skills for a moment. We need to match the programs with their correct respective inputs. We notice that in the zip the date modified for the files are in generation order; i.e. the challenge writer generated each program, then its respective input file. So we use date modified to pair up the files and we don't need to reverse them at all. Then we just do a quick bytewise diff on the program results to extract the flag. Note: the outputted files are in out.zip, it's zipped because they're very compressible (warning: uncompressed size is 500MB) Some of the pairs are out of order so we just make a bootstrap script to properly run the files. When we do a diff on the files we see that each file gives us one character and position of the flag. So we write a quick script to parse it out. <REDACTED_FLAG>

## Concept

Let's apply some critical thinking skills for a moment. We need to match the programs with their correct respective inputs. We notice that in the zip the date modified for the files are in generation order; i.e. the challenge writer generated each program, then its respective input file. So we use date modified to pair up the files and we don't need to reverse them at all. Then we just do a quick bytewise diff on the program results to extract the flag. Note: the outputted files are in out.zip, it's zipped because they're very compressible (warning: uncompressed size is 500MB) Some of the pairs are out of order so we just make a bootstrap script to properly run the files. When we do a diff on the files we see that each file gives us one character and position of the flag. So we write a quick script to parse it out. <REDACTED_FLAG>

## Objective

Reproduce the documented solution for super 500 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
ls -1t | xargs -L2 echo > list.txt
less list.txt
tail -n 10 list.txt
banana64.script monkeyDo4366303
banana49.script monkeyDo6941106
banana36.script monkeyDo2422799
monkeyDo9593780 banana25.script
monkeyDo3762441 banana16.script
banana9.script monkeyDo782443
banana4.script monkeyDo1554450
banana1.script monkeyDo8776659
monkeyDo2063837 banana0.script
runThis withThis.script
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
#!/usr/bin/env python
lines = open('list.txt').readlines()
with open('out.sh','w') as out:
    for i,l in enumerate(lines):
        parts = l.rstrip().split(' ')
        if parts[0].endswith('.script'):
            parts = parts[::-1]
        parts.append(i)
    print parts
        out.write("echo './HSF/%s ./HSF/%s >out/%d.txt'\n"%tuple(parts))
        out.write("./HSF/%s ./HSF/%s >out/%d.txt\n"%tuple(parts))
        out.write("echo\n")
        out.write("echo\n")
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
#!/usr/bin/env python
results = open('search.txt','r').readlines()
flag = [''] * 256
for l in results:
    l = l.rstrip().split(':')[1:][0].split(' is in place ')
    l[1] =int(l[1].strip(' of the flag'))
    flag[l[1]]=l[0]
flag = ''.join(flag)
print flag
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2017/csaw-hsf-2017/super-500/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/super-500/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

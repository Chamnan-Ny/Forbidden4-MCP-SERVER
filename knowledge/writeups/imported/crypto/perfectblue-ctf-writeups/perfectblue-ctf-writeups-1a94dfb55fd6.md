# EZDSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04AEC0B553403584`
> Repository: perfectblue/ctf-writeups
> Original path: 2019/midnightsun-ctf-2019-quals/ezdsa/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/midnightsun-ctf-2019-quals/ezdsa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** 2019
**Difficulty:** 

## Description

Public 2019 write-up for EZDSA.

## Concept

Reproduce the documented solution for EZDSA and recover the flag.

## Objective

Reproduce the documented solution for EZDSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
pow(self.gen, u * bytes_to_long(m), self.q)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
assert(bytes_to_long(m) % (self.q - 1) != 0)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
r,s=(698847418084580852997663919979623019513778951409L, 629758878500372559472644038362239654961033814558L)
k=1
h = bytes_to_long(sha1('49364ce925ea6ada3d6dbadecc99ef45f2c997a5'.decode('hex')).digest())
rinv = pow(r, 0x926c99d24bd4d5b47adb75bd9933de8be5932f4bL - 2, 0x926c99d24bd4d5b47adb75bd9933de8be5932f4bL)
print ((s*k)-h) * rinv % 0x926c99d24bd4d5b47adb75bd9933de8be5932f4bL
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
>>> 39611266634150218411162254052999901308991
39611266634150218411162254052999901308991L
>>> hex(39611266634150218411162254052999901308991)
'0x746834745f7734735f653473795f65683fL'
>>> '746834745f7734735f653473795f65683f'.decode('hex')
'th4t_w4s_e4sy_eh?'
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2019/midnightsun-ctf-2019-quals/ezdsa/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/midnightsun-ctf-2019-quals/ezdsa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

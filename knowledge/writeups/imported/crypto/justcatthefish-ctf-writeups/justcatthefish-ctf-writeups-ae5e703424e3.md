# poetry

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB6EA2E4CE9D4350`
> Repository: justcatthefish/ctf-writeups
> Original path: 2023-04-14-PlaidCTF2023/misc_poetry/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/misc_poetry/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2023 04 14 PlaidCTF 2023
**Difficulty:** 

## Description

On the northern tip o' the Isle of Misque, there be an ol' pirate captain from ages past. He has many a treasure, and he may be willin' to share — if ye can help him reminisce about the songs and poems he used to recite with his hearties! Handout

## Concept

On the northern tip o' the Isle of Misque, there be an ol' pirate captain from ages past. He has many a treasure, and he may be willin' to share — if ye can help him reminisce about the songs and poems he used to recite with his hearties! Handout

## Objective

Reproduce the documented solution for poetry and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Astley

## Tools

netcat, strings, file

## Phases

### analysis: Astley

After that I spend about 14-20 hours on astley (not sure how long exactly). Here the code needs to print "100 bottles of bear" (using write syscall). The code needs to have the same vowel patterns and rhymes as Rick Astley's "Never Gonna Give You Up" (don't try to lie, you know it). I wrote a simple code to estimate if the assembly code is short enough (it's not perfect, I should have filtered out '?' characters). I spend some time on golfing the code so the numbers of free vowels left is at lea

```py
chall_max_vowel_count = 0
for x in astley:
		chall_max_vowel_count += len(x[1])
my_word_count = 0
for line in poem.lines():
		for word in line.words:
				my_word_count += 1
my_min_vowel_count = 0
for line in poem.lines():
		for word in line.words:
				mini_vowel = 10000000
				for pron in word.pronunciations:
						pron_vowels = sum(isinstance(p, Vowel) for p in pron)
						mini_vowel = min(mini_vowel, pron_vowels)
				my_min_vowel_count += mini_vowel
print(f'{chall_max_vowel_count = }')
print(f'{my_word_count = }')
print(f'{my_min_vowel_count = }')
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2023-04-14-PlaidCTF2023/misc_poetry/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/misc_poetry/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

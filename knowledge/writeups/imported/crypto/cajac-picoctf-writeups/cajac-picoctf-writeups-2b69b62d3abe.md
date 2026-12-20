# spelling-quiz

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7AFE8A0C15A55487`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoMini_by_redpwn/Cryptography/spelling-quiz.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_redpwn/Cryptography/spelling-quiz.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Unknown
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/210

## Concept

Challenge link: https://learn.cylabacademy.org/library/210

## Objective

Reproduce the documented solution for spelling-quiz and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyze the given files
- Analyze the given files (command 2)
- Analyze the given files (command 3)

## Tools

python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/210

**Expected:** Level: Medium
Points: 100
Tags: picoMini by redpwn, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: BROWNIEINMOTION

Description:
I found the flag, but my brother wrote a program to encrypt all his text files. 
He has a spelling quiz study guide too, but I don't know if that helps.

Hints:
(None)

### analysis: Analyze the given files

Let's start by looking at the given files. First the python script The script encrypts all .txt files in the current directory and all its subdirectories. The files are encrypted with a simple substitution cipher. Then we check the first lines of the study-guide.txt file and how many words it contains And last but not least we check the encrypted flag It looks like the first <REDACTED_FLAG> is omitted and we need to add them later.

```python
import random
import os

files = [
    os.path.join(path, file)
    for path, dirs, files in os.walk('.')
    for file in files
    if file.split('.')[-1] == 'txt'
]

alphabet = list('abcdefghijklmnopqrstuvwxyz')
random.shuffle(shuffled := alphabet[:])
dictionary = dict(zip(alphabet, shuffled))

for filename in files:
    text = open(filename, 'r').read()
    encrypted = ''.join([
        dictionary[c]
        if c in dictionary else c
        for c in text
    ])
    open(filename, 'w').write(encrypted)
```

### analysis: Analyze the given files (command 2)

Let's start by looking at the given files. First the python script The script encrypts all .txt files in the current directory and all its subdirectories. The files are encrypted with a simple substitution cipher. Then we check the first lines of the study-guide.txt file and how many words it contains And last but not least we check the encrypted flag It looks like the first <REDACTED_FLAG> is omitted and we need to add them later.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Cryptography/spelling-quiz]
└─$ head study-guide.txt
nxsuvjujrf
ipawfpzms
hsffrvfpsd
cpedjzdsl
ajdmsjrmjb
yjrbjupdmsl
zdmunsmmiz
wajrbfszjp
bjzphsffpcjajdl
wsmvajuv

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Cryptography/spelling-quiz]
└─$ wc -l study-guide.txt
272543 study-guide.txt
```

### analysis: Analyze the given files (command 3)

Let's start by looking at the given files. First the python script The script encrypts all .txt files in the current directory and all its subdirectories. The files are encrypted with a simple substitution cipher. Then we check the first lines of the study-guide.txt file and how many words it contains And last but not least we check the encrypted flag It looks like the first <REDACTED_FLAG> is omitted and we need to add them later.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Cryptography/spelling-quiz]
└─$ cat flag.txt
efsvpez_dvf_bmh_kxiefb_myfs_gpz_kxzd_djsfb
```

### analysis: Break the cipher

To break the substitution cipher I installed and used Subbreaker. It was new tool for me so I needed to check its help I first tried the entire study-guide.txt file as input but it seemed to take quite a while so I aborted the run. Then I tried only the first 50 lines of the file but the key became corrupt with at least one faulty substitution. However, the first 100 lines worked just fine So the substitution key is pcubfwhvjknairmetszdxygolq.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Cryptography/spelling-quiz]
└─$ head -n 100 study-guide.txt | ~/python_venvs/subbreaker/bin/subbreaker break
Alphabet: abcdefghijklmnopqrstuvwxyz
Key:      pcubfwhvjknairmetszdxygolq
Fitness: 90.41
Nbr keys tried: 6825
Keys per second: 8261
Execution time (seconds): 0.826
Plaintext:
kurchicine
malfeasor
greenheart
baptistry
litorinoid
vindicatory
stockrooms
flindersia
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Cryptography/spelling-quiz]
└─$ ~/python_venvs/subbreaker/bin/subbreaker -h        
usage: subbreaker [-h] {break,decode,encode,fitness,quadgrams,info,version} ...

A collection of tools to work with substitution ciphers

positional arguments:
  {break,decode,encode,fitness,quadgrams,info,version}
                        subcommands to execute
    break               break a substitution cipher
    decode              decode a substitution cipher with a given key
    encode              encode a plaintext with a given key
    fitness             calculate the fitness for a given plaintext
    quadgrams           create quadgrams from a given text corpus
    info                print various information about the quadgram file
    version             print the version of the tool

options:
  -h, --help            show this help message and exit

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Cryptography/spelling-quiz]
└─$ ~/python_v

### flag_recovery: Get the flag

I used subbreaker to decode the flag but needed help with the parameters once again Finally, time to get the plain text (with its ending redacted) For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Cryptography/spelling-quiz]
└─$ ~/python_venvs/subbreaker/bin/subbreaker decode -h
usage: subbreaker decode [-h] (--key  | --keyword ) [--alphabet ] [--text  | --ciphertext ] [--plaintext ]

options:
  -h, --help           show this help message and exit
  --key        key containing all characters from the alphabet. The key can be specified case insensitive, may not contain any non-alphabetical characters, and every character of the
                       alphabet must be present exactly once.
  --keyword    a case-insensitive keyword used to build the key. The key is created by writing out the keyword, removing repeated letters in it, then writing all the remaining letters in
                       the alphabet in the usual order. E.g., the keyword "ZEBRAS" leads to the key "zebrascdfghijklmnopqtuvwxy".
  --alphabet   a string of characters which build the alphabet. Lower and upper characters are treated the same. By default, 'abcdefghijklmnopqrstuvwxyz' is used, but any character is
                       allowed (including the blank and e.g., umlauts). The length of the alphabet may not exceed 32 characters.
  --text       string containing the input text. Note, that line breaks and blanks might require shell escaping.
  --ciphertext   name of the file containing the input text. If neither --text nor --ciphertext is given, the text will be read from STDIN.
  --plaintext    name of the file the output is written to. If it is not given, the output is printed to STDOUT.
```

### flag_recovery: Get the flag (command 2)

I used subbreaker to decode the flag but needed help with the parameters once again Finally, time to get the plain text (with its ending redacted) For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Cryptography/spelling-quiz]
└─$ ~/python_venvs/subbreaker/bin/subbreaker decode --key pcubfwhvjknairmetszdxygolq --ciphertext flag.txt
perhaps_
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoMini_by_redpwn/Cryptography/spelling-quiz.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_redpwn/Cryptography/spelling-quiz.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Bruteforce Timing 500 - Misc Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3E4E6BC634D5A16`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Misc/Bruteforce Timing/readme.md
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Misc/Bruteforce%20Timing/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

Did you know that it would take about 317 years to brute force a 16 digits pin? (Flag format: <REDACTED_FLAG>) Note: This isn't a reverse engineering task! Hints: Check timing-based side-channel attacks. Something about the execution time of checks on some pins is weird. You could tell it takes longer. Check out this article.

## Concept

In this challenge, we're provided with only one file. A quick analysis reveals that it's a linux executable. When you execute it, it prompts you for a 16 digit pin and then it validates it. The task's description said it's not a reverse engeineering task (although it could be quite possible to get the pin that way) and bruteforcing a 16 digit pin is out of the question. The task's name hints to something related to timing and bruteforce. A quick search into timing based attack would give us some hints to solve this task. Timing attacks measure how long a computer takes to perform a certain operation to gain knowledge about the data the system is working on. While there are many factors that

## Objective

Reproduce the documented solution for Bruteforce Timing 500 - Misc Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Initial Analysis (command 3)

## Tools

python, file

## Phases

### analysis: Initial Analysis

In this challenge, we're provided with only one file. A quick analysis reveals that it's a linux executable. When you execute it, it prompts you for a 16 digit pin and then it validates it. The task's description said it's not a reverse engeineering task (although it could be quite possible to get the pin that way) and bruteforcing a 16 digit pin is out of the question. The task's name hints to something related to timing and bruteforce. A quick search into timing based attack would give us some

```bash
└─$ file tryme
tryme: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), statically linked, no section header
```

**Expected:** reveals that it's a linux executable.

### analysis: Initial Analysis (command 2)

In this challenge, we're provided with only one file. A quick analysis reveals that it's a linux executable. When you execute it, it prompts you for a 16 digit pin and then it validates it. The task's description said it's not a reverse engeineering task (although it could be quite possible to get the pin that way) and bruteforcing a 16 digit pin is out of the question. The task's name hints to something related to timing and bruteforce. A quick search into timing based attack would give us some

```bash
└─$ ./tryme
Enter your 16-digit PIN: 1233452929292928
Access denied.
```

**Expected:** reveals that it's a linux executable.

### analysis: Initial Analysis (command 3)

In this challenge, we're provided with only one file. A quick analysis reveals that it's a linux executable. When you execute it, it prompts you for a 16 digit pin and then it validates it. The task's description said it's not a reverse engeineering task (although it could be quite possible to get the pin that way) and bruteforcing a 16 digit pin is out of the question. The task's name hints to something related to timing and bruteforce. A quick search into timing based attack would give us some

```py
import subprocess
import time

def test_pin(executable_path, input_data):
    start_time = time.time()

    process = subprocess.Popen(executable_path, 
                                stdin=subprocess.PIPE, 
                                stdout=subprocess.PIPE, 
                                stderr=subprocess.PIPE)
    
    output, error = process.communicate(input=input_data.encode())
    end_time = time.time()
    execution_time = end_time - start_time

    print(f"Provided pin:{input_data}")
    print(f"Execution time: {execution_time:.4f} seconds")
    print(f"Output: {output.decode()}")

executable_path = "./tryme"

for i in range(10):
    input_data = str(str(i) * 16)
    test_pin(executable_path, input_data)
```

**Expected:** reveals that it's a linux executable.

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Misc/Bruteforce Timing/readme.md`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Misc/Bruteforce%20Timing/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

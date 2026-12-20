# two-sum

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EC4FFD190F5609B6`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Binary_Exploitation/two-sum.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Binary_Exploitation/two-sum.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/382

## Concept

Challenge link: https://learn.cylabacademy.org/library/382

## Objective

Reproduce the documented solution for two-sum and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyse the C file
- Analyse the C file (command 2)
- Choose the numbers

## Tools

netcat, python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/382

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2023, Binary Exploitation, C, make
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MUBARAK MIKAIL

Description:
Can you solve this?

What two positive numbers can make this possible: n1 > n1 + n2 OR n2 > n1 + n2

Enter them here nc saturn.picoctf.net 57782.
 
Hints:
1. Integer overflow
2. Not necessarily a math problem

### analysis: Analyse the C file

With this small background in mind, let's look at the C source code starting with the main function And then the addIntOvf function where the verification is done Here we see that there are two ways to get the flag: 1. Add two positive numbers which sum is negative 2. Add two negative numbers which sum is positive The first way is the easiest to picture in your mind so let's go for that.

```c
int main() {
    int num1, num2, sum;
    FILE *flag;
    char c;

    printf("n1 > n1 + n2 OR n2 > n1 + n2 \n");
    fflush(stdout);
    printf("What two positive numbers can make this possible: \n");
    fflush(stdout);
    
    if (scanf("%d", &num1) && scanf("%d", &num2)) {
        printf("You entered %d and %d\n", num1, num2);
        fflush(stdout);
        sum = num1 + num2;
        if (addIntOvf(sum, num1, num2) == 0) {
            printf("No overflow\n");
            fflush(stdout);
            exit(0);
        } else if (addIntOvf(sum, num1, num2) == -1) {
            printf("You have an integer overflow\n");
            fflush(stdout);
        }

        if (num1 > 0 || num2 > 0) {
            flag = fopen("flag.txt","r");
            if(flag == NULL){
                printf("flag not found: please run this on the server\n");
                fflush(stdout);
                exit(0);
            }
            char buf[60];
            fgets(buf, 59, flag);
            printf("YOUR FLAG IS: %s\n", buf);
            fflush(stdout);
            exit(0);
        }
    }
    return 0;
}
```

**Expected:** we see that there are two ways to get the flag: 1.

### analysis: Analyse the C file (command 2)

With this small background in mind, let's look at the C source code starting with the main function And then the addIntOvf function where the verification is done Here we see that there are two ways to get the flag: 1. Add two positive numbers which sum is negative 2. Add two negative numbers which sum is positive The first way is the easiest to picture in your mind so let's go for that.

```c
static int addIntOvf(int result, int a, int b) {
    result = a + b;
    if(a > 0 && b > 0 && result  0)
        return -1;
    return 0;
}
```

**Expected:** we see that there are two ways to get the flag: 1.

### analysis: Choose the numbers

Assuming it's a 32-bit machine, we can calculate the largest signed number in Python Let's take this as the first number and any rather small number, such as 1337, as the second number. Connect to the server and input the numbers For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Binary_Exploitation/two-sum]
└─$ python
Python 3.10.9 (main, Dec  7 2022, 13:47:07) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> 2**31-1
2147483647
```

### analysis: Choose the numbers (command 2)

Assuming it's a 32-bit machine, we can calculate the largest signed number in Python Let's take this as the first number and any rather small number, such as 1337, as the second number. Connect to the server and input the numbers For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Binary_Exploitation/two-sum]
└─$ nc saturn.picoctf.net 57782
n1 > n1 + n2 OR n2 > n1 + n2
What two positive numbers can make this possible:
2147483647
1337
You entered 2147483647 and 1337
You have an integer overflow
YOUR FLAG IS: <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Binary_Exploitation/two-sum.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Binary_Exploitation/two-sum.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

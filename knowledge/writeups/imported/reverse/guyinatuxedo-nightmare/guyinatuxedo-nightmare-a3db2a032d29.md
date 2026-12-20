# CSAW 2019 beleaf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DF02E814776005B7`
> Repository: guyinatuxedo/nightmare
> Original path: modules/03-beginner_re/csaw19_beleaf/readme.md
> Source: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/03-beginner_re/csaw19_beleaf/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Looking at the main function at 0x1008a1, we see this: So we can see, it starts off by scanning in input. If our input is less than 0x21 (33) bytes, the code exits (so our input probably has to be 33) bytes, Looking at it later, we see that it enters into a for loop. It will run each character through the transformFunc (or at least until the code calls exit). It will then compare the output of that functions (stored in transformedInput) against the corresponding character in the bss array desiredOutput (characters are stored at offsets of 8) bytes. If the two are not equivalent, exit is called and we fail the challenge. We can see the contents of desiredOutput by double clicking on it. When

## Concept

Looking at the main function at 0x1008a1, we see this: So we can see, it starts off by scanning in input. If our input is less than 0x21 (33) bytes, the code exits (so our input probably has to be 33) bytes, Looking at it later, we see that it enters into a for loop. It will run each character through the transformFunc (or at least until the code calls exit). It will then compare the output of that functions (stored in transformedInput) against the corresponding character in the bss array desiredOutput (characters are stored at offsets of 8) bytes. If the two are not equivalent, exit is called and we fail the challenge. We can see the contents of desiredOutput by double clicking on it. When

## Objective

Reproduce the documented solution for CSAW 2019 beleaf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing
- Reversing (command 2)
- Reversing (command 3)

## Tools

checksec, file

## Phases

### analysis: Reversing

Looking at the main function at 0x1008a1, we see this: So we can see, it starts off by scanning in input. If our input is less than 0x21 (33) bytes, the code exits (so our input probably has to be 33) bytes, Looking at it later, we see that it enters into a for loop. It will run each character through the transformFunc (or at least until the code calls exit). It will then compare the output of that functions (stored in transformedInput) against the corresponding character in the bss array desire

Documented artifact:
undefined8 main(void)

{
  size_t inputLen;
  long transformedInput;
  long in_FS_OFFSET;
  ulong i;
  char input [136];
  long stackCanary;
 
  stackCanary = *(long *)(in_FS_OFFSET + 0x28);
  printf("Enter the flag\n>>> ");
  __isoc99_scanf(&DAT_00100a78,input);
  inputLen = strlen(input);
  if (inputLen < 0x21) {
    puts("Incorrect!");
                    /* WARNING: Subroutine does not return */
    exit(1);
  }
  i = 0;
  while (i < inputLen) {
    transformedInput = transformFunc(input[i]);
    if (transformedInput != *(long *)(&desiredOutput + i * 8)) {
      puts("Incorrect!");
                    /* WARNING: Subroutine does not return */
      exit(1);
    }
    i = i + 1;
  }
  puts("Correct!");
  if (stackCanary != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return 0;
}

**Expected:** we see this: So we can see, it starts off by scanning in input.

**Fallback:** If the two are not equivalent, exit is called and we fail the challenge.

### analysis: Reversing (command 2)

Looking at the main function at 0x1008a1, we see this: So we can see, it starts off by scanning in input. If our input is less than 0x21 (33) bytes, the code exits (so our input probably has to be 33) bytes, Looking at it later, we see that it enters into a for loop. It will run each character through the transformFunc (or at least until the code calls exit). It will then compare the output of that functions (stored in transformedInput) against the corresponding character in the bss array desire

Documented artifact:
desiredOutput                                   XREF[2]:     main:0010096b(*),
                                                                                          main:00100972(R)  
        003014e0 01              ??         01h
        003014e1 00              ??         00h
        003014e2 00              ??         00h
        003014e3 00              ??         00h
        003014e4 00              ??         00h
        003014e5 00              ??         00h
        003014e6 00              ??         00h
        003014e7 00              ??         00h
        003014e8 09              ??         09h
        003014e9 00              ??         00h
        003014ea 00              ??         00h
        003014eb 00              ??         00h
        003014ec 00              ??         00h
        003014ed 00              ??         00h
        003014ee 00              ??         00h
        003014ef 00              ??         00h
        003014f0 11

**Expected:** we see this: So we can see, it starts off by scanning in input.

**Fallback:** If the two are not equivalent, exit is called and we fail the challenge.

### analysis: Reversing (command 3)

Looking at the main function at 0x1008a1, we see this: So we can see, it starts off by scanning in input. If our input is less than 0x21 (33) bytes, the code exits (so our input probably has to be 33) bytes, Looking at it later, we see that it enters into a for loop. It will run each character through the transformFunc (or at least until the code calls exit). It will then compare the output of that functions (stored in transformedInput) against the corresponding character in the bss array desire

Documented artifact:
long transformFunc(char input)

{
  long i;
 
  i = 0;
  while ((i != -1 && ((int)input != *(int *)(&lookup + i * 4)))) {
    if ((int)input < *(int *)(&lookup + i * 4)) {
      i = i * 2 + 1;
    }
    else {
      if (*(int *)(&lookup + i * 4) < (int)input) {
        i = (i + 1) * 2;
      }
    }
  }
  return i;
}

**Expected:** we see this: So we can see, it starts off by scanning in input.

**Fallback:** If the two are not equivalent, exit is called and we fail the challenge.

## Source

- Repository: `guyinatuxedo/nightmare`
- Path: `modules/03-beginner_re/csaw19_beleaf/readme.md`
- Commit: `c1d643aeade6893944fea413694dbd46f56fa197`
- URL: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/03-beginner_re/csaw19_beleaf/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

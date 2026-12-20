# Multicheck (re)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-08C282B76DFF2E1C`
> Repository: p4-team/ctf
> Original path: 2018-04-11-hitb-quals/re_multicheck/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-04-11-hitb-quals/re_multicheck/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2018 04 11 Hitb Quals
**Difficulty:** 

## Description

Public 2018 04 11 hitb quals write-up for Multicheck (re).

## Concept

Public 2018 04 11 hitb quals write-up for Multicheck (re).

## Objective

Reproduce the documented solution for Multicheck (re) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```java
static {
	System.loadLibrary("check");
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
int sub_1380(int arg0, int arg1, int arg2) {
    stack[2043] = r4;
    *((sp - 0x14) + 0xfffffffffffffffc) = r8;
    r5 = arg0;
    r8 = arg2;
    r6 = arg1;
    r4 = *0x474c;
    if (r4 == 0x0) {
            r4 = malloc(0x100);
            *0x474c = r4;
            *0x4750 = malloc(0x100);
    }
    sprintf(r4, 0x1450);
    readlink(*0x474c, *0x4750, 0x100);
    if (sub_1318(*0x4750, "claz.dex") != 0x0) {
            if (*(int8_t *)0x4754 == 0x0) {
                    r4 = malloc(**0x3f40);
                    if (**0x3f40 >= 0x1) {
                            r0 = 0xe9;
                            r1 = 0x0;
                            do {
                                    *(r4 + r1) = *(int8_t *)(*0x3f44 + r1) ^ r0;
                                    r1 = r1 + 0x1;
                                    r0 = r0 + 0x1;
                            } while (r1 < **0x3f40);
                    }
                    write(r5, r4, **0x3f40);
                    free(r4);
                    *0x4754 = 0x1;
            }
            r0 = r8;
    }
    else {
            r0 = loc_29c4();
    }
    return r0;
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```java
public static boolean CheckReal(String str) {
	return Arrays.equals(CheckReal.m1a(str.getBytes()), f1b);
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```java
static byte[] decode8Bytes(byte[] inputData, int startIndex) {
        int[] combined = CheckReal.combine8BytesIntoTwo32bitInts(inputData, startIndex);
        int firstInt = combined[0];
        int secondInt = combined[1];
        int i5 = 0;
        for (int i = 0; i > 5) + const4);
            firstInt -= (((secondInt > 5) + const2);
            i5 += 1640531527;
        }
        int[] result = new int[2];
        result[0] = firstInt;
        result[1] = secondInt;
        return CheckReal.splitIntoSeparateBytes(result);
    }
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```java
public static void main(String[] args) {
        StringBuilder flag = new StringBuilder();
        for (int i = 0; i < 32; i += 8) {
            byte[] expectedInput = CheckReal.decode8Bytes(f1b, i);
            flag.append(new String(expectedInput));
        }
        System.out.println(flag);
    }
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-04-11-hitb-quals/re_multicheck/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-04-11-hitb-quals/re_multicheck/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Casino

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84B56EA9C2B39A65`
> Repository: apoirrier/CTFs-writeups
> Original path: SharkyCTF2020/Crypto/Casino.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Crypto/Casino.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** SharkyCTF 2020
**Difficulty:** 

## Description

We are given an APK file. I fire Android Studio and run the APK on an emulator. There are 2 relevant tabs: one for training and one for getting the flag. On the training tab, we need to guess the next number, and as we see the first result the range is quite high. To get the flag, we need to guess the next 2 numbers.

## Concept

Reproduce the documented solution for Casino and recover the flag.

## Objective

Reproduce the documented solution for Casino and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Solution
- Solution (command 2)

## Tools

file

## Phases

### exploitation: Solution

Let's dive into the dissassembled code (found on Android Studio by clicking on classes.dex and browsing the com folder). By displaying the bytecode, we see a few lines that catch our attention : So they are actually using the Random from java.util. A quick look at the Java doc shows that: The class uses a 48-bit seed, which is modified using a linear congruential formula. Instances of java.util.Random are not cryptographically secure. So we learn that it is not secure, and it is linear so 2 numb

Documented artifact:
.field final synthetic val$myRandom:Ljava/util/Random;
.line 40
iget-object p1, p0, Lcom/example/casino/ui/home/HomeFragment$1;->val$myRandom:Ljava/util/Random;
invoke-virtual {p1}, Ljava/util/Random;->nextInt()I
move-result p1
int-to-long v1, p1

**Expected:** we see a few lines that catch our attention : So they are actually using the Random from java.

### exploitation: Solution (command 2)

Let's dive into the dissassembled code (found on Android Studio by clicking on classes.dex and browsing the com folder). By displaying the bytecode, we see a few lines that catch our attention : So they are actually using the Random from java.util. A quick look at the Java doc shows that: The class uses a 48-bit seed, which is modified using a linear congruential formula. Instances of java.util.Random are not cryptographically secure. So we learn that it is not secure, and it is linear so 2 numb

```java
import java.util.Random;

public class Casino {
    // implemented after https://docs.oracle.com/javase/7/docs/api/java/util/Random.html
    public static int next(final long seed) {
        final int bits = 32;
        final long seed2 = (seed * 0x5DEECE66DL + 0xBL) & ((1L >> (48 - bits));
    }

    public static void main(final String[] args) {
        System.out.println("Starting");
        final long i1 = -583975528L;
        final long i2 = 1737279113L;
        long seed = 0;
        for (int i = 0; i < 65536; i++) {
            seed = i1 * 65536 + i;
            if (next(seed) == i2) {
                System.out.println("Seed found: " + seed);
                break;
            }
        }
        final Random random = new Random((seed ^ 0x5DEECE66DL) & ((1L << 48) - 1));
        final int o1 = random.nextInt();
        final int o2 = random.nextInt();
        final int o3 = random.nextInt();
        final long mul = (long)o2*(long)o3;
        System.out.println("So we have that nextInt is: "+o1+" and the product one is: "+mul+" with seed: "+seed);

    }
}
```

**Expected:** we see a few lines that catch our attention : So they are actually using the Random from java.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `SharkyCTF2020/Crypto/Casino.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Crypto/Casino.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

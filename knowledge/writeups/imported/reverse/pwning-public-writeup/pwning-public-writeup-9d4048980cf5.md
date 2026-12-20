# Tamarin

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EAB2C6E89D84CBC6`
> Repository: pwning/public-writeup
> Original path: twctf2020/tamarin/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/tamarin/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Twctf 2020
**Difficulty:** 

## Description

Tamarin.7z - Provided 7z file Tamarin.apk - Challenge APK source/ - Source code recovered with mono_unbundle and ILSpy Solver.cs - Flag derivation script

## Concept

Tamarin.7z - Provided 7z file Tamarin.apk - Challenge APK source/ - Source code recovered with mono_unbundle and ILSpy Solver.cs - Flag derivation script

## Objective

Reproduce the documented solution for Tamarin and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Decompilation
- Func4()` Walkthrough
- Func4()` Walkthrough (command 2)
- Func4()` Walkthrough (command 3)

## Tools

file, ghidra

## Phases

### analysis: Decompilation

Now that the app's behavior is known, the validation function needs to be analyzed. Android Studio shows a java folder that doesn't contain anything interesting besides mono and xamarin.android directories. Xamarin and Mono are both .NET technologies, so the source of the program likely is not written in Java. The cpp directory is much more interesting. It contains many .dll.so files, one is named libaot-Tamarin.dll.so: I was hopeful at this point and loaded it into Ghidra for analysis. After pl

```bash
file libaot-Tamarin.dll.so
libaot-Tamarin.dll.so: ELF 32-bit LSB shared object, ARM, EABI5 version 1 (SYSV), dynamically linked, stripped
```

**Expected:** apktool d Tamarin.apk
mono_unbundle Tamarin/lib/armeabi-v7a/libmonodroid_bundle_app.so dlls/

### exploitation: `Func4()` Walkthrough

1. The input text is passed to Func4() to be validated. 2. Func4() verifies that the length of the input string is 88 3. 22 lists are constructed, each with 33 elements. The first element of each list is always a concatenation of the input bytes. For instance, p@$$w0rd... would turn into list[0][0] = p@$$.ToUInt32(); list[1][0] = w0rd.ToUInt32();. The next 32 elements come from a pre-defined array of integers called equations_arr 4. Each list is sent through Func2() with a random number 1000 tim

Documented artifact:
if (Check.Func4(((TextView)flagText).get_Text()))
{
  ((TextView)flagText).set_Text("The flag is <REDACTED_FLAG>");
}

### exploitation: `Func4()` Walkthrough (command 2)

1. The input text is passed to Func4() to be validated. 2. Func4() verifies that the length of the input string is 88 3. 22 lists are constructed, each with 33 elements. The first element of each list is always a concatenation of the input bytes. For instance, p@$$w0rd... would turn into list[0][0] = p@$$.ToUInt32(); list[1][0] = w0rd.ToUInt32();. The next 32 elements come from a pre-defined array of integers called equations_arr 4. Each list is sent through Func2() with a random number 1000 tim

Documented artifact:
// equations_arr.GetLength(0) is 22, 22 * 4 == 88
if (array.Length != equations_arr.GetLength(0) * 4)
{
  return false;
}

### exploitation: `Func4()` Walkthrough (command 3)

1. The input text is passed to Func4() to be validated. 2. Func4() verifies that the length of the input string is 88 3. 22 lists are constructed, each with 33 elements. The first element of each list is always a concatenation of the input bytes. For instance, p@$$w0rd... would turn into list[0][0] = p@$$.ToUInt32(); list[1][0] = w0rd.ToUInt32();. The next 32 elements come from a pre-defined array of integers called equations_arr 4. Each list is sent through Func2() with a random number 1000 tim

Documented artifact:
// go through loop 22 times
for (int j = 0; j  list2 = new List();
  // create uint from four input characters
  list2.Add(BitConverter.ToUInt32(array, j * 4));
  // copy remaining elements from equations_arr
  for (int k = 0; k < equations_arr.GetLength(1); k++)
  {
    list2.Add(equations_arr[j, k]);
  }
  list.Add(list2);
}

### exploitation: `Func2()` And `Func1()` Walkthrough

This function multiplies a value in the input list with the output of Func1() and adds it to the recursive call of Func2() with coefficent index subtracted by one. We need to know what Func1() is doing to make sense of this. Luckily it's just a pow function! This is enough information to turn Func2() into a readable equation: Func2(coefficients, x, pos) = coefficients[pos] * x^pos + coefficients[pos-1] * x^pos-1 + ... coefficients[0] * x^0

Documented artifact:
private static uint Func2(List coefficients, uint x, int pos)
{
  // base case
  if (pos == -1)
  {
    return 0u;
  }
  uint num = coefficients[pos] * Func1(x, pos);
  return num + Func2(coefficients, x, pos - 1);
}

**Expected:** output of Func1() and adds it to the recursive call of Func2() with coefficent index subtracted by one.

### exploitation: `Func2()` And `Func1()` Walkthrough (command 2)

This function multiplies a value in the input list with the output of Func1() and adds it to the recursive call of Func2() with coefficent index subtracted by one. We need to know what Func1() is doing to make sense of this. Luckily it's just a pow function! This is enough information to turn Func2() into a readable equation: Func2(coefficients, x, pos) = coefficients[pos] * x^pos + coefficients[pos-1] * x^pos-1 + ... coefficients[0] * x^0

Documented artifact:
private static uint Func1(uint x, int n)
{
  // raise x to the nth power
  uint num = 1u;
  for (int i = 0; i < n; i++)
  {
    num *= x;
  }
  return num;
}

**Expected:** output of Func1() and adds it to the recursive call of Func2() with coefficent index subtracted by one.

### flag_recovery: Deriving The Flag

We know that num starts off as a randomly generated number that stabilizes over time. This number will be equal to the last value in the list. Let's plug the numbers we know into the Func2() equation, taking the first list as an example. Since the number stabilizes, we know that after some number of iterations the input num and output num are the same which is critical for solving this equation: Solving for the left-hand side of this equation gives the first four flag characters! I modified the

Documented artifact:
Func2(list, num, pos) = list[pos] * num^pos + list[pos-1] * num^pos-1 + ... coefficients[1] * num^1 + coefficients[0] * num^0
Func2(first_list, 3903653528u, 31) = 3695085832u*3903653528u^31 + 3485949926u*3903653528u^30 + ... + 2921822136u*3903653528u + first_four_flag_chars*1
3903653528u = 3695085832u*3903653528u^31 + 3485949926u*3903653528u^30 + ... + 2921822136u*3903653528u + first_four_flag_chars*1
3903653528u - (3695085832u*3903653528u^31 + 3485949926u*3903653528u^30 + ... + 2921822136u*3903653528u) =  first_four_flag_chars

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2020/tamarin/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/tamarin/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

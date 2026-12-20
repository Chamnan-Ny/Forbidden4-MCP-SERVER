# flat white

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-09C3DBDF4C8512C1`
> Repository: BSidesSF/ctf-2023-release
> Original path: flat-white/solution/writeup.md
> Source: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/flat-white/solution/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2023 Release
**Difficulty:** 

## Description

Back in February when I worked on CVE-2023-0669, I had to learn a bunch of Java stuff quickly! The vulnerability is basically a Java object that's serialized and encrypted with a static key. I'm actually writing this challenge and CTF write-up on February 8, 2023, only a couple days after the AttackerKB write-up of the vulnerability. Now that's a pipeline! In order to reverse engineer the encryption code, I wanted to make sure I was getting the correct values and found myself trying to call a variety of functions in their .jar files, some of which were protected or private. I'd never done that before, so I had to learn how! And it seemed like a useful skill to pass on to others, hence this c

## Concept

Back in February when I worked on CVE-2023-0669, I had to learn a bunch of Java stuff quickly! The vulnerability is basically a Java object that's serialized and encrypted with a static key. I'm actually writing this challenge and CTF write-up on February 8, 2023, only a couple days after the AttackerKB write-up of the vulnerability. Now that's a pipeline! In order to reverse engineer the encryption code, I wanted to make sure I was getting the correct values and found myself trying to call a variety of functions in their .jar files, some of which were protected or private. I'd never done that before, so I had to learn how! And it seemed like a useful skill to pass on to others, hence this c

## Objective

Reproduce the documented solution for flat white and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- flat-white` and `flat-white-extra-shot
- flat-white` and `flat-white-extra-shot` (command 2)
- flat-white` and `flat-white-extra-shot` (command 3)

## Tools

file

## Phases

### analysis: `flat-white` and `flat-white-extra-shot`

Back in February when I worked on CVE-2023-0669, I had to learn a bunch of Java stuff quickly! The vulnerability is basically a Java object that's serialized and encrypted with a static key. I'm actually writing this challenge and CTF write-up on February 8, 2023, only a couple days after the AttackerKB write-up of the vulnerability. Now that's a pipeline! In order to reverse engineer the encryption code, I wanted to make sure I was getting the correct values and found myself trying to call a va

```java
public class Solve
{
  public static void main(String[] args) {
    org.bsidessf.ctf.Flag.printFlag();
  }
}
```

### analysis: `flat-white` and `flat-white-extra-shot` (command 2)

Back in February when I worked on CVE-2023-0669, I had to learn a bunch of Java stuff quickly! The vulnerability is basically a Java object that's serialized and encrypted with a static key. I'm actually writing this challenge and CTF write-up on February 8, 2023, only a couple days after the AttackerKB write-up of the vulnerability. Now that's a pipeline! In order to reverse engineer the encryption code, I wanted to make sure I was getting the correct values and found myself trying to call a va

Documented artifact:
$ javac -cp '.:FlatWhite.jar' Solve.java
$ java -cp '.:FlatWhite.jar' Solve
<REDACTED_FLAG>

### analysis: `flat-white` and `flat-white-extra-shot` (command 3)

Back in February when I worked on CVE-2023-0669, I had to learn a bunch of Java stuff quickly! The vulnerability is basically a Java object that's serialized and encrypted with a static key. I'm actually writing this challenge and CTF write-up on February 8, 2023, only a couple days after the AttackerKB write-up of the vulnerability. Now that's a pipeline! In order to reverse engineer the encryption code, I wanted to make sure I was getting the correct values and found myself trying to call a va

```java
import java.lang.reflect.Method;

public class Solve
{
  public static void main(String[] args) throws Exception {
    Method method = org.bsidessf.ctf.Flag.class.getDeclaredMethod("printFlag");
    method.setAccessible(true);
    method.invoke(null);
  }
}
```

## Source

- Repository: `BSidesSF/ctf-2023-release`
- Path: `flat-white/solution/writeup.md`
- Commit: `d70810417443c014be4496ece97787db2d75e7ee`
- URL: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/flat-white/solution/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

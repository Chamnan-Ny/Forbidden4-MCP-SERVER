# simple string obfuscator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C72E5A00D9366FDC`
> Repository: BSidesSF/ctf-2023-release
> Original path: flat-white/challenge/simple-string-obfuscator/readme.md
> Source: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/flat-white/challenge/simple-string-obfuscator/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2023 Release
**Difficulty:** 

## Description

Simple String obfuscator ==== Use this simple tool to hide real string constants from decompilation. Usage Generate byte-array from pseudo-random integers. Copy output to your code: Result Before: doSomethingWithSecret("hello"); After: doSomethingWithSecret((new Object() { int t; public String toString() { byte[] buf = new byte[5]; t = 1220204165; buf[0] = (byte) (t >>> 4); t = 1731395377; buf[1] = (byte) (t >>> 15); t = -1241489993; buf[2] = (byte) (t >>> 23); t = 56640078; buf[3] = (byte) (t >>> 19); t = 350056403; buf[4] = (byte) (t >>> 8); return new String(buf); } }.toString())); [1]: http://2.bp.blogspot.com/-zvc45ju5qs8/U6K8CUfOCCI/AAAAAAAAFYc/5lptaMNmXro/s1600/android-app-secretkey.jpg

## Concept

Simple String obfuscator ==== Use this simple tool to hide real string constants from decompilation. Usage Generate byte-array from pseudo-random integers. Copy output to your code: Result Before: doSomethingWithSecret("hello"); After: doSomethingWithSecret((new Object() { int t; public String toString() { byte[] buf = new byte[5]; t = 1220204165; buf[0] = (byte) (t >>> 4); t = 1731395377; buf[1] = (byte) (t >>> 15); t = -1241489993; buf[2] = (byte) (t >>> 23); t = 56640078; buf[3] = (byte) (t >>> 19); t = 350056403; buf[4] = (byte) (t >>> 8); return new String(buf); } }.toString())); [1]: http://2.bp.blogspot.com/-zvc45ju5qs8/U6K8CUfOCCI/AAAAAAAAFYc/5lptaMNmXro/s1600/android-app-secretkey.jpg

## Objective

Reproduce the documented solution for simple string obfuscator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
./obfuscate_string.sh hello
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
(new Object() {
    int t;
    public String toString() {
        byte[] buf = new byte[5];
        t = 1220204165; buf[0] = (byte) (t >>> 4);
        t = 1731395377; buf[1] = (byte) (t >>> 15);
        t = -1241489993; buf[2] = (byte) (t >>> 23);
        t = 56640078; buf[3] = (byte) (t >>> 19);
        t = 350056403; buf[4] = (byte) (t >>> 8);
        return new String(buf);
    }
}.toString())

## Source

- Repository: `BSidesSF/ctf-2023-release`
- Path: `flat-white/challenge/simple-string-obfuscator/readme.md`
- Commit: `d70810417443c014be4496ece97787db2d75e7ee`
- URL: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/flat-white/challenge/simple-string-obfuscator/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# EKOPARTY CTF 2016 : jvm-25

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7DDB5FBB3105032E`
> Repository: ctfs/write-ups-2016
> Original path: ekoparty-ctf-2016/reversing/jvm-25/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/ekoparty-ctf-2016/reversing/jvm-25/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Ekoparty CTF 2016
**Difficulty:** 

## Description

First begin by searching for the term JVM, which should be listed as Java Virtual Machine (basically allows Java to run on nearly any device). Downloading the .zip file and extracting the contents should reveal a .class file. If you have ever worked with Java programming (or Google Java bytecodes) you should see the Java program files compile into .class files. I Googled Java class file to java file where I found this website which, when I uploaded the .class file, provided me with the following Java code: You can run this code using Java, or by reading it, you can see the flag is simply all the numbers below 1337 added together. I wrote this quick Python script to get the output: <REDACTED_FLAG>

## Concept

First begin by searching for the term JVM, which should be listed as Java Virtual Machine (basically allows Java to run on nearly any device). Downloading the .zip file and extracting the contents should reveal a .class file. If you have ever worked with Java programming (or Google Java bytecodes) you should see the Java program files compile into .class files. I Googled Java class file to java file where I found this website which, when I uploaded the .class file, provided me with the following Java code: You can run this code using Java, or by reading it, you can see the flag is simply all the numbers below 1337 added together. I wrote this quick Python script to get the output: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for EKOPARTY CTF 2016 : jvm-25 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, file

## Phases

### analysis: Write-up

First begin by searching for the term JVM, which should be listed as Java Virtual Machine (basically allows Java to run on nearly any device). Downloading the .zip file and extracting the contents should reveal a .class file. If you have ever worked with Java programming (or Google Java bytecodes) you should see the Java program files compile into .class files. I Googled Java class file to java file where I found this website which, when I uploaded the .class file, provided me with the following

```java
public class EKO {
    public static void main(String[] arrstring) {
        int n = 0;
        for (int i = 0; i < 1337; ++i) {
            n += i;
        }
        String string = "<REDACTED_FLAG>";
    }
}
```

**Expected:** reveal a .

### analysis: Write-up (command 2)

First begin by searching for the term JVM, which should be listed as Java Virtual Machine (basically allows Java to run on nearly any device). Downloading the .zip file and extracting the contents should reveal a .class file. If you have ever worked with Java programming (or Google Java bytecodes) you should see the Java program files compile into .class files. I Googled Java class file to java file where I found this website which, when I uploaded the .class file, provided me with the following

```python
n = 0
for i in range(0, 1337):
  n += i
print("<REDACTED_FLAG>")
```

**Expected:** reveal a .

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `ekoparty-ctf-2016/reversing/jvm-25/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/ekoparty-ctf-2016/reversing/jvm-25/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

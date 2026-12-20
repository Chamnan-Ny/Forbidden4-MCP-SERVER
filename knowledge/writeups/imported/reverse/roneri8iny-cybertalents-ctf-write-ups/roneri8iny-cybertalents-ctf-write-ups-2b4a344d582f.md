# I am a Legend Write-Up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BB2C60D882ECF89E`
> Repository: Roneri8iny/CyberTalents-CTF-Write-Ups
> Original path: I am a Legend.md
> Source: https://github.com/Roneri8iny/CyberTalents-CTF-Write-Ups/blob/60fc7b760efc28e05e90a1f2d153d605c11e3528/I%20am%20a%20Legend.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Unknown
**Difficulty:** 

## Description

In software development, the term Obfuscation basically refers to the technique of making the source code of some application/program difficult to read for some other person, letting the functionality be the same as it was earlier.

## Concept

In software development, the term Obfuscation basically refers to the technique of making the source code of some application/program difficult to read for some other person, letting the functionality be the same as it was earlier.

## Objective

Reproduce the documented solution for I am a Legend Write-Up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How Obfuscation?
- How Obfuscation?* (command 2)

## Phases

### analysis: *How Obfuscation?*

1. Garbage Code Insertion 2. Encoding (Custom / Pre-defined methods) atob() --> for decoding a base64 encoded string btoa() --> for encoding a string to base64 3. Renaming functions and variables In this case, the developers rename the functions and variables with gibberish text, hexadecimal patterns etc to make the reading and debugging process harder for someone who’s not familiar with the flow of control of the code. After decoding that code using http://deobfuscatejavascript.com/ we got: The

```javascript
String.fromCharCode(102, 117, 110, 99, 116, 105, 111, 110, 32, 99, 104, 101, 99, 107, 40, 41, 123, 10, 10, 118, 97, 114, 32, 117, 115, 101, 114, 32, 61, 32, 100, 111, 99, 117, 109, 101, 110, 116, 91, 34, 103, 101, 116, 69, 108, 101, 109, 101, 110, 116, 66, 121, 73, 100, 34, 93, 40, 34, 117, 115, 101, 114, 34, 41, 91, 34, 118, 97, 108, 117, 101, 34, 93, 59, 10, 118, 97, 114, 32, 112, 97, 115, 115, 32, 61, 32, 100, 111, 99, 117, 109, 101, 110, 116, 91, 34, 103, 101, 116, 69, 108, 101, 109, 101, 110, 116, 66, 121, 73, 100, 34, 93, 40, 34, 112, 97, 115, 115, 34, 41, 91, 34, 118, 97, 108, 117, 101, 34, 93, 59, 10, 10, 105, 102, 40, 117, 115, 101, 114, 61, 61, 34, 67, 121, 98, 101, 114, 34, 32, 38, 38, 32, 112, 97, 115, 115, 61, 61, 32, 34, 84, 97, 108, 101, 110, 116, 34, 41, 123, 97, 108, 101, 114, 116, 40, 34, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 67, 111, 110, 103, 114, 97, 116, 122, 32, 92, 110, 32, 70, 108, 97, 103, 58, 32, 123, 74, 52, 86, 52, 95, 83, 99, 114, 49, 80, 116, 95, 49, 83, 95, 83, 48, 95, 68, 52, 77, 78, 95, 70, 85, 78, 125, 34, 41, 59, 125, 32, 10, 101, 108, 115, 101, 32, 123, 97, 108, 101, 114, 116, 40, 34, 119, 114, 111, 110, 103, 32, 80, 97, 115, 115, 119, 111, 114, 100, 34, 41, 59, 125, 125)
```

**Expected:** we see the flag, the username and password.

### analysis: *How Obfuscation?* (command 2)

1. Garbage Code Insertion 2. Encoding (Custom / Pre-defined methods) atob() --> for decoding a base64 encoded string btoa() --> for encoding a string to base64 3. Renaming functions and variables In this case, the developers rename the functions and variables with gibberish text, hexadecimal patterns etc to make the reading and debugging process harder for someone who’s not familiar with the flow of control of the code. After decoding that code using http://deobfuscatejavascript.com/ we got: The

```javascript
'function check(){\n\nvar user = document["getElementById"]("user")["value"];\nvar pass = document["getElementById"]("pass")["value"];\n\nif(user=="Cyber" && pass== "Talent"){alert("                      Congratz \\n Flag: {J4V4_Scr1Pt_1S_S0_D4MN_FUN}");} \nelse {alert("wrong Password");}}'
```

**Expected:** we see the flag, the username and password.

## Source

- Repository: `Roneri8iny/CyberTalents-CTF-Write-Ups`
- Path: `I am a Legend.md`
- Commit: `60fc7b760efc28e05e90a1f2d153d605c11e3528`
- URL: https://github.com/Roneri8iny/CyberTalents-CTF-Write-Ups/blob/60fc7b760efc28e05e90a1f2d153d605c11e3528/I%20am%20a%20Legend.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

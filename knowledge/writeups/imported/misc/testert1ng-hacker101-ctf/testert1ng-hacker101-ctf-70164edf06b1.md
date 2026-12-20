# Intentional Exercise - FLAG0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-34FAC64CBEA6FFBD`
> Repository: testert1ng/hacker101-ctf
> Original path: intentional_exercise/flag0/README.md
> Source: https://github.com/testert1ng/hacker101-ctf/blob/dabdea75ac6d72ae5796e5809f4a9330ff9ec301/intentional_exercise/flag0/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hacker 101 CTF
**Difficulty:** 

## Description

On app load, a request is sening to server and got an flag link. However, the result shows invalid request

## Concept

On app load, a request is sening to server and got an flag link. However, the result shows invalid request

## Objective

Reproduce the documented solution for Intentional Exercise - FLAG0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Dex to Jar
- 0x03 Code Review
- 0x03 Code Review (command 2)
- 0x04 Get Hash

## Tools

file

## Phases

### analysis: Dex to Jar

Use [dex2jar][1] to convert to jar. So we got level13-dex2jar.jar now.

Documented artifact:
d2j-dex2jar.bat -f ./level13.apk

### analysis: 0x03 Code Review

The full source can be found at [MainActivity.java][3] The request hash is generated with the secret key s00p3rs3cr3tk3y and the message payload str3 with SHA-256 However, the first request [hash][4] is just the secret key without any payload. http://127.0.0.1/xxxxxxxxxx/appRoot?&hash=61f4518d844a9bd27bb971e55a23cd6cf3a9f5ef7f46285461cf6cf135918a1a

```java
MessageDigest messageDigest = MessageDigest.getInstance("SHA-256");
messageDigest.update("s00p3rs3cr3tk3y".getBytes(StandardCharsets.UTF_8));
messageDigest.update(str3.getBytes(StandardCharsets.UTF_8));
byte[] arrayOfByte = messageDigest.digest();
```

### analysis: 0x03 Code Review (command 2)

The full source can be found at [MainActivity.java][3] The request hash is generated with the secret key s00p3rs3cr3tk3y and the message payload str3 with SHA-256 However, the first request [hash][4] is just the secret key without any payload. http://127.0.0.1/xxxxxxxxxx/appRoot?&hash=61f4518d844a9bd27bb971e55a23cd6cf3a9f5ef7f46285461cf6cf135918a1a

Documented artifact:
SHA-256(s00p3rs3cr3tk3y) = 61f4518d844a9bd27bb971e55a23cd6cf3a9f5ef7f46285461cf6cf135918a1a

### analysis: 0x04 Get Hash

There is another piece of code shows the hint. and So the payload string after the index of 28 should be So we need to encrypt /flagBearer with secret key s00p3rs3cr3tk3y for this hash. Try use this online [tool][5].

```java
Uri uri = getIntent().getData();
str3 = uri.toString().substring(28);
```

**Expected:** shows the hint.

### analysis: 0x04 Get Hash (command 2)

There is another piece of code shows the hint. and So the payload string after the index of 28 should be So we need to encrypt /flagBearer with secret key s00p3rs3cr3tk3y for this hash. Try use this online [tool][5].

Documented artifact:

**Expected:** shows the hint.

### analysis: 0x04 Get Hash (command 3)

There is another piece of code shows the hint. and So the payload string after the index of 28 should be So we need to encrypt /flagBearer with secret key s00p3rs3cr3tk3y for this hash. Try use this online [tool][5].

```java
"http://level13.hacker101.com".substring(28);
```

**Expected:** shows the hint.

## Source

- Repository: `testert1ng/hacker101-ctf`
- Path: `intentional_exercise/flag0/README.md`
- Commit: `dabdea75ac6d72ae5796e5809f4a9330ff9ec301`
- URL: https://github.com/testert1ng/hacker101-ctf/blob/dabdea75ac6d72ae5796e5809f4a9330ff9ec301/intentional_exercise/flag0/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

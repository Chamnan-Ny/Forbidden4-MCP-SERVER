# Vault Door Training

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F65ADA6E1D788EC`
> Repository: patorsiang/ctf-writeups
> Original path: practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/vault-door-training/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/vault-door-training/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CyLab Academy / picoCTF
**Difficulty:** 

## Description

The challenge gives the Java source code for a training vault door. The goal is to read the source and recover the password that opens the vault. This is beginner reverse engineering, but there is no binary analysis yet. The source code is available, so the first move is to read the password check.

## Concept

The challenge gives the Java source code for a training vault door. The goal is to read the source and recover the password that opens the vault. This is beginner reverse engineering, but there is no binary analysis yet. The source code is available, so the first move is to read the password check.

## Objective

Reproduce the documented solution for Vault Door Training and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- First Observations
- First Observations (command 2)
- Key Idea
- Solution Walkthrough

## Tools

file

## Phases

### analysis: First Observations

The program asks for one input: Then it removes the flag wrapper before checking the password: That means if the full input is: the value passed into checkPassword is only:

```java
System.out.print("Enter vault password: ");
String userInput = scanner.next();
```

**Expected:** <REDACTED_FLAG>
...
example

### analysis: First Observations (command 2)

The program asks for one input: Then it removes the flag wrapper before checking the password: That means if the full input is: the value passed into checkPassword is only:

```java
String input = userInput.substring("<REDACTED_FLAG>".length(),userInput.length()-1);
```

**Expected:** <REDACTED_FLAG>
...
example

### analysis: Key Idea

Read the validation function before guessing. The important function is: password.equals(...) compares the user-controlled password to the exact string inside the quotes. So the inner password is: Because main strips off <REDACTED_FLAG>, the full flag wraps that inner password back in the picoCTF format.

```java
public boolean checkPassword(String password) {
    return password.equals("w4rm1ng_Up_w1tH_jAv4_000HPpgh7Ph");
}
```

**Expected:** w4rm1ng_Up_w1tH_jAv4_000HPpgh7Ph

### exploitation: Solution Walkthrough

Open the Java file: Find checkPassword: Output: Build the full flag:

```bash
sed -n '1,120p' VaultDoorTraining.java
```

**Expected:** public boolean checkPassword(String password) {
    return password.equals("w4rm1ng_Up_w1tH_jAv4_000HPpgh7Ph");
}
...
<REDACTED_FLAG>

### exploitation: Solution Walkthrough (command 2)

Open the Java file: Find checkPassword: Output: Build the full flag:

```bash
rg -n "checkPassword|equals" VaultDoorTraining.java
```

**Expected:** public boolean checkPassword(String password) {
    return password.equals("w4rm1ng_Up_w1tH_jAv4_000HPpgh7Ph");
}
...
<REDACTED_FLAG>

### analysis: Commands Or Script

No script needed. The solve is source inspection: Optional verification if Java is installed: Expected output:

```bash
sed -n '1,120p' VaultDoorTraining.java
rg -n "checkPassword|equals" VaultDoorTraining.java
```

**Expected:** Enter vault password: <REDACTED_SECRET> granted.

### analysis: Commands Or Script (command 2)

No script needed. The solve is source inspection: Optional verification if Java is installed: Expected output:

```bash
javac VaultDoorTraining.java
printf '<REDACTED_FLAG>\n' | java VaultDoorTraining
```

**Expected:** Enter vault password: <REDACTED_SECRET> granted.

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- Source code is often the fastest path in beginner reverse engineering.
- Look for comparison functions like equals, ==, strcmp, or
- Pay attention to input preprocessing. Here, the program removes
- Hard-coded secrets are not secret once an attacker can read the source.

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/vault-door-training/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/vault-door-training/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

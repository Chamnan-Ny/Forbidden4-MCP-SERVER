---
id: challenge-sandbox-evasion-79c69c
name: Sandbox Evasion
description: Welcome to Sandbox Evasion Lots of companies deploy a “Defense in Depth” strategy, which refers to implementing security in layers, so if one layer fails, there should be another one that an adversary must evade. In this room, we will be focusing on one unique type of active defense; Sandboxes. Sandboxes provide a safe way to analyze a potentially malicious file and observe the effects on the system and return if the executable is malicious or not. Learning Objectives In this room, we will learn about Sandboxes in-depth; by the time you finish this room, you will gain a better understanding of
category: pwn
triggers: [sandbox evasion, shellcode, unknown, sandbox, evasion]
tools: [python, file, x64dbg]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-3b57d69cb03c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# Sandbox Evasion

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-3b57d69cb03c.json` (`TECH-973EF8F4A5AAE54C`)
**Source validation:** `imported`

## When to use

- Sandbox Evasion
- shellcode
- Unknown

## Steps

### 1. Common Sandbox Evasion Techniques

An Introduction to Sandbox Evasion Now that you have a general idea of what Malware Sandboxes are, we can move on to learning some evasion techniques at a high level. We will be breaking this down into four different categories; in the next task, we will implement four different evasion techniques (one from each category), so you can leave this room with some practical knowledge to help out in your Red Team operations. We will be covering the following four broad categories: Sleeping through San

### 2. Implementing Various Evasion Techniques

Diving into Sandbox Evasion With this base code acquired, we will take our first step into the world of Sandbox Evasion. We're going to start with our sleep because it is the simplest. Taking a Nap We can take our template code from the previous task and add a Sleep statement for 120,000MS to it. This translates to roughly 120 seconds or 2 minutes. Generally, you would want a time closer to 5 minutes to be sure; however, 2 minutes will suffice for testing purposes. We'll now add our Sleep statem Documented artifact: int main() { if (isDomainController == TRUE) { downloadAndExecute(); } else { cout << "Domain Controller Not Found!"; } }

**Expected:** showing our Sleep bypass function worked as intended.

### 3. Implementing Various Evasion Techniques (command 2)

Diving into Sandbox Evasion With this base code acquired, we will take our first step into the world of Sandbox Evasion. We're going to start with our sleep because it is the simplest. Taking a Nap We can take our template code from the previous task and add a Sleep statement for 120,000MS to it. This translates to roughly 120 seconds or 2 minutes. Generally, you would want a time closer to 5 minutes to be sure; however, 2 minutes will suffice for testing purposes. We'll now add our Sleep statem Documented artifact: BOOL checkIP() { // Declare the Website URL that we would like to vicit const char* websiteURL = ""; // Create an Internet Stream to access the website IStream* stream; // Create a string variable where we will store the string data received from the website string s; // Create a space in memory where we will store our IP Address char buff[35]; unsigned long bytesRead; // Open an Internet stream to the remote website URLOpenBlockingStreamA(0, websiteURL, &stream, 0, 0); // 

**Expected:** showing our Sleep bypass function worked as intended.

### 4. Implementing Various Evasion Techniques (command 3)

Diving into Sandbox Evasion With this base code acquired, we will take our first step into the world of Sandbox Evasion. We're going to start with our sleep because it is the simplest. Taking a Nap We can take our template code from the previous task and add a Sleep statement for 120,000MS to it. This translates to roughly 120 seconds or 2 minutes. Generally, you would want a time closer to 5 minutes to be sure; however, 2 minutes will suffice for testing purposes. We'll now add our Sleep statem Documented artifact: int main(){ if(checkIP() == TRUE){ downloadAndExecute(); return 0; } else { cout << "HTTP/418 - I'm a Teapot!"; return 0; } }

**Expected:** showing our Sleep bypass function worked as intended.

### 5. DIY Sandbox Evasion Challenge

The Great Escape Now that you have gained some experience in escaping Sandboxes, it's time for a challenge! In this task, you will be utilizing the code from Task 4 to implement the "Ultimate Sandbox Evasion" method to escape TryHackMe's Sandbox program! In order to escape the Sandbox, you must implement the following techniques: Check and see if the device is joined to an Active Directory Domain Check if the system memory is greater than 1GB of RAM Implement an outbound HTTP request to 10.10.10

**Expected:** C:\Users\Administrator\Desktop\Materials\> .\SandboxChecker.exe C:\Users\TryHackMe\Materials\SandboxEvasion.exe [+] Memory Check found! [+] Network Check found! [+] GeoFilter Check found! [+] Sleep Check found! Congratulations! Here is your flag:

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

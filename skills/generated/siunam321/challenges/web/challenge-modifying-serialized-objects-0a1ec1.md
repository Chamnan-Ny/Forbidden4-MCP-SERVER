---
id: challenge-modifying-serialized-objects-0a1ec1
name: Modifying serialized objects
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Modifying serialized objects! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [modifying serialized objects, deserialization, unknown, modifying, serialized, objects]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-ed5b87e1cc8a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Modifying serialized objects

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-ed5b87e1cc8a.json` (`TECH-14EFB8757935FF8E`)
**Source validation:** `imported`

## When to use

- Modifying serialized objects
- deserialization
- Unknown

## Steps

### 1. Exploitation

Login as user wiener: Burp Suite HTTP history: When we successfully logged in, a new session cookie has been set: URL decoded: As you can see, the last character is =, which is a padding character in base64! Let's base64 decode that: As you can see, the decoded base64 string is a serialized PHP object! Let's break it down: O:4:"User" means there is an User object, and it's length is 4 characters long 2 means there are 2 attributes: s:8:"username" means the first attribute is called username, and Documented artifact: Tzo0OiJVc2VyIjoyOntzOjg6InVzZXJuYW1lIjtzOjY6IndpZW5lciI7czo1OiJhZG1pbiI7YjowO30=

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Insecure-Deserialization] └─# php serialization.php [+] Serialized: object(__PHP_Incomplete_Class)#1 (3) { ["__PHP_Incomplete_Class_Name"]=> string(4) "User" ["username"]=> string(6) "wiener" ["admin"]=> bool(false) } ... ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Insecure-Deserialization] └─# php serialization.php [+] Serialized: object(__PHP_Incomplete_Class)#1 (3) { ["__PHP_Incomplete_Class_Name"]=> string(4) "User" ["username"]=> string(6) "wiener" ["ad

### 2. Exploitation (command 2)

Login as user wiener: Burp Suite HTTP history: When we successfully logged in, a new session cookie has been set: URL decoded: As you can see, the last character is =, which is a padding character in base64! Let's base64 decode that: As you can see, the decoded base64 string is a serialized PHP object! Let's break it down: O:4:"User" means there is an User object, and it's length is 4 characters long 2 means there are 2 attributes: s:8:"username" means the first attribute is called username, and Documented artifact: ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Insecure-Deserialization] └─# echo -n 'Tzo0OiJVc2VyIjoyOntzOjg6InVzZXJuYW1lIjtzOjY6IndpZW5lciI7czo1OiJhZG1pbiI7YjowO30=' | base64 -d O:4:"User":2:{s:8:"username";s:6:"wiener";s:5:"admin";b:0;}

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Insecure-Deserialization] └─# php serialization.php [+] Serialized: object(__PHP_Incomplete_Class)#1 (3) { ["__PHP_Incomplete_Class_Name"]=> string(4) "User" ["username"]=> string(6) "wiener" ["admin"]=> bool(false) } ... ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Insecure-Deserialization] └─# php serialization.php [+] Serialized: object(__PHP_Incomplete_Class)#1 (3) { ["__PHP_Incomplete_Class_Name"]=> string(4) "User" ["username"]=> string(6) "wiener" ["ad

### 3. Exploitation (command 3)

Login as user wiener: Burp Suite HTTP history: When we successfully logged in, a new session cookie has been set: URL decoded: As you can see, the last character is =, which is a padding character in base64! Let's base64 decode that: As you can see, the decoded base64 string is a serialized PHP object! Let's break it down: O:4:"User" means there is an User object, and it's length is 4 characters long 2 means there are 2 attributes: s:8:"username" means the first attribute is called username, and

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Insecure-Deserialization] └─# php serialization.php [+] Serialized: object(__PHP_Incomplete_Class)#1 (3) { ["__PHP_Incomplete_Class_Name"]=> string(4) "User" ["username"]=> string(6) "wiener" ["admin"]=> bool(false) } ... ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Insecure-Deserialization] └─# php serialization.php [+] Serialized: object(__PHP_Incomplete_Class)#1 (3) { ["__PHP_Incomplete_Class_Name"]=> string(4) "User" ["username"]=> string(6) "wiener" ["ad

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

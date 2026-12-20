---
id: challenge-java-code-analysis-94cd4c
name: Java Code Analysis!?!
description: Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆
category: web
triggers: [java code analysis, jwt, picoctf, java, code, analysis]
tools: [burpsuite, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-eb94b6313d88
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Java Code Analysis!?!

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-eb94b6313d88.json` (`TECH-51C9770D90A6EC99`)
**Source validation:** `imported`

## When to use

- Java Code Analysis!?!
- jwt
- picoCTF

## Steps

### 1. Enumeration

Home page: Let's login with the provided credentials! In here, we can see there are 3 books! In this challenge, we're provided with the source code: Burp Suite HTTP history: When we're logged in, it'll response us a *JWT* (JSON Web Token)!! Note: It's highlighted in green because of the "JSON Web Tokens" extension in Burp Suite. JSON Web Tokens (JWTs) are a standardized format for sending cryptographically signed JSON data between systems. They can theoretically contain any kind of data, but are Documented artifact: { "role": "Free", "iss": "bookshelf", "exp": 1679579451, "iat": 1678974651, "userId": 1, "email": "user" }

**Expected:** ┌[siunam♥earth]-(~/ctf/picoCTF-2023/Web-Exploitation/Java-Code-Analysis!?!)-[2023.03.16|14:08:34(HKT)] └> file bookshelf-pico.zip bookshelf-pico.zip: Zip archive data, at least v2.0 to extract, compression method=store ┌[siunam♥earth]-(~/ctf/picoCTF-2023/Web-Exploitation/Java-Code-Analysis!?!)-[2023.03.16|14:08:35(HKT)] └> unzip bookshelf-pico.zip Archive: bookshelf-pico.zip creating: gradle/ creating: gradle/wrapper/ inflating: gradle/wrapper/gradle-wrapper.jar inflating: gradle/wrapper/gradle-

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

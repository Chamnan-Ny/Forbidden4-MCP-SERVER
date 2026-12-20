---
id: challenge-detecting-nosql-injection-ad7957
name: Detecting NoSQL injection
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Detecting NoSQL injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [detecting nosql injection, general, unknown, detecting, nosql, injection]
tools: [burpsuite, strings]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-77c4e984cab2
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Detecting NoSQL injection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-77c4e984cab2.json` (`TECH-A40B879123A65A48`)
**Source validation:** `imported`

## When to use

- Detecting NoSQL injection
- general
- Unknown

## Steps

### 1. Enumeration

Home page: In here, we can filter which products we want. Burp Suite HTTP history: When we clicked the "Gifts" button, it'll send a GET request to /filter with parameter category. Hmm... It seems like the /filter endpoint is interacting with the database, and search for "Gifts" related products. That being said, let's hunt for SQL/NoSQL injection! Detecting syntax injection in MongoDB: Consider a shopping application that displays products in different categories. When the user selects the Fizzy Documented artifact: https://insecure-website.com/product/lookup?category=fizzy

### 2. Enumeration (command 2)

Home page: In here, we can filter which products we want. Burp Suite HTTP history: When we clicked the "Gifts" button, it'll send a GET request to /filter with parameter category. Hmm... It seems like the /filter endpoint is interacting with the database, and search for "Gifts" related products. That being said, let's hunt for SQL/NoSQL injection! Detecting syntax injection in MongoDB: Consider a shopping application that displays products in different categories. When the user selects the Fizzy

```bash
this.category == 'fizzy'
```

### 3. Enumeration (command 3)

Home page: In here, we can filter which products we want. Burp Suite HTTP history: When we clicked the "Gifts" button, it'll send a GET request to /filter with parameter category. Hmm... It seems like the /filter endpoint is interacting with the database, and search for "Gifts" related products. That being said, let's hunt for SQL/NoSQL injection! Detecting syntax injection in MongoDB: Consider a shopping application that displays products in different categories. When the user selects the Fizzy Documented artifact: '"`{ ;$Foo} $Foo \xYZ

### 4. Exploitation

Confirming conditional behavior: After detecting a vulnerability, the next step is to determine whether you can influence boolean conditions using NoSQL syntax. To test this, send two requests, one with a false condition and one with a true condition. For example you could use the conditional statements ' && 0 && 'x and ' && 1 && 'x as follows: If the application behaves differently, this suggests that the false condition impacts the query logic, but the true condition doesn't. This indicates th Documented artifact: https://insecure-website.com/product/lookup?category=fizzy'+%26%26+0+%26%26+'x

**Expected:** ' && 0 && 'x

### 5. Exploitation (command 2)

Confirming conditional behavior: After detecting a vulnerability, the next step is to determine whether you can influence boolean conditions using NoSQL syntax. To test this, send two requests, one with a false condition and one with a true condition. For example you could use the conditional statements ' && 0 && 'x and ' && 1 && 'x as follows: If the application behaves differently, this suggests that the false condition impacts the query logic, but the true condition doesn't. This indicates th Documented artifact: https://insecure-website.com/product/lookup?category=fizzy'+%26%26+1+%26%26+'x

**Expected:** ' && 0 && 'x

### 6. Exploitation (command 3)

Confirming conditional behavior: After detecting a vulnerability, the next step is to determine whether you can influence boolean conditions using NoSQL syntax. To test this, send two requests, one with a false condition and one with a true condition. For example you could use the conditional statements ' && 0 && 'x and ' && 1 && 'x as follows: If the application behaves differently, this suggests that the false condition impacts the query logic, but the true condition doesn't. This indicates th Documented artifact: https://insecure-website.com/product/lookup?category=fizzy%27%7c%7c%31%7c%7c%27

**Expected:** ' && 0 && 'x

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

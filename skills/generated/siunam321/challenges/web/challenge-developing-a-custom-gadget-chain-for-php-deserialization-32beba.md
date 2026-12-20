---
id: challenge-developing-a-custom-gadget-chain-for-php-deserialization-32beba
name: Developing a custom gadget chain for PHP deserialization
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Developing a custom gadget chain for PHP deserialization! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆
category: web
triggers: [developing a custom gadget chain for php deserialization, deserialization, unknown, developing, custom, gadget, chain, php]
tools: [burpsuite, curl, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-896da21317a4
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Developing a custom gadget chain for PHP deserialization

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-896da21317a4.json` (`TECH-8F53E8751A9413AF`)
**Source validation:** `imported`

## When to use

- Developing a custom gadget chain for PHP deserialization
- deserialization
- Unknown

## Steps

### 1. Exploitation

Login as user wiener: Burp Suite HTTP history: When we successfully logged in, it'll set a new session cookie: In the last character, it has a =, which is a padding for base64 encoding. Let's decode that: As you can see, it's a PHP serialized object. It has an object called User, and that object has 2 attributes: username = wiener, access_token = yjwsn1xzl0ib8u5a51y7se56zpsyl7h4. View source page: In here, we see there is an element, which points to /cgi-bin/libs/CustomTemplate.php. We can try t Documented artifact: Tzo0OiJVc2VyIjoyOntzOjg6InVzZXJuYW1lIjtzOjY6IndpZW5lciI7czoxMjoiYWNjZXNzX3Rva2VuIjtzOjMyOiJ5andzbjF4emwwaWI4dTVhNTF5N3NlNTZ6cHN5bDdoNCI7fQ==

**Expected:** we see there is an element, which points to /cgi-bin/libs/CustomTemplate.

### 2. Exploitation (command 2)

Login as user wiener: Burp Suite HTTP history: When we successfully logged in, it'll set a new session cookie: In the last character, it has a =, which is a padding for base64 encoding. Let's decode that: As you can see, it's a PHP serialized object. It has an object called User, and that object has 2 attributes: username = wiener, access_token = yjwsn1xzl0ib8u5a51y7se56zpsyl7h4. View source page: In here, we see there is an element, which points to /cgi-bin/libs/CustomTemplate.php. We can try t

```bash
╭─root at siunam in ~/ctf/Portswigger-Labs/Insecure-Deserialization 2023-01-12 - 19:44:10
╰─○ echo 'Tzo0OiJVc2VyIjoyOntzOjg6InVzZXJuYW1lIjtzOjY6IndpZW5lciI7czoxMjoiYWNjZXNzX3Rva2VuIjtzOjMyOiJ5andzbjF4emwwaWI4dTVhNTF5N3NlNTZ6cHN5bDdoNCI7fQ==' | base64 -d
O:4:"User":2:{s:8:"username";s:6:"wiener";s:12:"access_token";s:32:"yjwsn1xzl0ib8u5a51y7se56zpsyl7h4";}
```

**Expected:** we see there is an element, which points to /cgi-bin/libs/CustomTemplate.

### 3. Exploitation (command 3)

Login as user wiener: Burp Suite HTTP history: When we successfully logged in, it'll set a new session cookie: In the last character, it has a =, which is a padding for base64 encoding. Let's decode that: As you can see, it's a PHP serialized object. It has an object called User, and that object has 2 attributes: username = wiener, access_token = yjwsn1xzl0ib8u5a51y7se56zpsyl7h4. View source page: In here, we see there is an element, which points to /cgi-bin/libs/CustomTemplate.php. We can try t Documented artifact:

**Expected:** we see there is an element, which points to /cgi-bin/libs/CustomTemplate.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

---
id: challenge-php-srand-time-abusing-d969f0
name: php srand time abusing
description: For example, assume website uses the above function that generates random numbers or strings to be used for authentications such as activation code, multi-factor security code. In such cases, we can replace the “time()” function with the “strtotime()” to make the result to be non-random.
category: pwn
triggers: [php srand time abusing, general, unknown, php, srand, time, abusing]
tools: [strings]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-04f7dbc11bd6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# php srand time abusing

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-04f7dbc11bd6.json` (`TECH-301B17FC35437A47`)
**Source validation:** `imported`

## When to use

- php srand time abusing
- general
- Unknown

## Steps

### 1. Investigation

For example, assume website uses the above function that generates random numbers or strings to be used for authentications such as activation code, multi-factor security code. In such cases, we can replace the “time()” function with the “strtotime()” to make the result to be non-random.

```bash
function generate_random_number() {
	srand(time());
	// Some code for generating random number...
	return random_numbers;
}
```

### 2. 1. Send Request

First off, send the request for executing the desired function e.g. “generate_random_number” that uses “srand(time())”. See the HTTP response header. We can get the time such as “08:31:35” so copy this. Documented artifact: Date: Thu, 09 Mar 2023 08:31:35 GMT

### 3. 2. Generate Non-Random Result

We can insert the above Date time as the attribute of “strtotime()” function as follow. Now execute the above function in PHP playground. We can get the same result no matter how many times we run it.

```bash
function generate_random_number() {
    srand(strtotime("08:31:35"));
    // Some code for generating random number...
    echo random_numbers;
}
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

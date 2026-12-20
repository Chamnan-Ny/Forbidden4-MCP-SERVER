---
id: challenge-cbc-cipher-block-chaining-e1498d
name: CBC - Cipher Block Chaining
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.
category: crypto
triggers: [cbc - cipher block chaining, aes, unknown, cbc, cipher, block, chaining]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-5b0fd130b526
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CBC - Cipher Block Chaining

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-5b0fd130b526.json` (`TECH-778E429A9C61314B`)
**Source validation:** `imported`

## When to use

- CBC - Cipher Block Chaining
- aes
- Unknown

## Steps

### 1. How to exploit

You could use https://github.com/AonCyberLabs/PadBuster to exploit this kind of vulnerability or just do In order to test if the cookie of a site is vulnerable you could try: Encoding 0 means that base64 is used (but others are available, check the help menu). You could also abuse this vulnerability to encrypt new data. For example, imagine that the content of the cookie is "_user=MyUsername_", then you may change it to "\_user=administrator\_" and escalate privileges inside the application. You

```bash
perl ./padBuster.pl http://{target_ip}/index.php "RVJDQrwUdTRWJUVUeBKkEA==" 8 -encoding 0 -cookies "login=RVJDQrwUdTRWJUVUeBKkEA=="
```

**Expected:** sudo apt-get install padbuster

### 2. How to exploit (command 2)

You could use https://github.com/AonCyberLabs/PadBuster to exploit this kind of vulnerability or just do In order to test if the cookie of a site is vulnerable you could try: Encoding 0 means that base64 is used (but others are available, check the help menu). You could also abuse this vulnerability to encrypt new data. For example, imagine that the content of the cookie is "_user=MyUsername_", then you may change it to "\_user=administrator\_" and escalate privileges inside the application. You

```bash
perl ./padBuster.pl http://{target_ip}/index.php "RVJDQrwUdTRWJUVUeBKkEA==" 8 -encoding 0 -cookies "login=RVJDQrwUdTRWJUVUeBKkEA==" -plaintext "user=administrator"
```

**Expected:** sudo apt-get install padbuster

### 3. How to exploit (command 3)

You could use https://github.com/AonCyberLabs/PadBuster to exploit this kind of vulnerability or just do In order to test if the cookie of a site is vulnerable you could try: Encoding 0 means that base64 is used (but others are available, check the help menu). You could also abuse this vulnerability to encrypt new data. For example, imagine that the content of the cookie is "_user=MyUsername_", then you may change it to "\_user=administrator\_" and escalate privileges inside the application. You

```bash
perl ./padBuster.pl http://{target_ip}/index.php "" 8 -encoding 0 -cookies "hcon=RVJDQrwUdTRWJUVUeBKkEA==" -error "Invalid padding"
```

**Expected:** sudo apt-get install padbuster

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

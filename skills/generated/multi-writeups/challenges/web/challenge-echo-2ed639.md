---
id: challenge-echo-2ed639
name: echo
description: Using \something\ we get command injection. Running \ls\ we can see index.php in the current directory. We can cat it out!:
category: web
triggers: [echo, path_traversal, unknown]
tools: []
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: xnomas-nahamcon-2021-writeups-5815f6895748
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# echo

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-nahamcon-2021-writeups-5815f6895748.json` (`TECH-6A3EFB0174808D11`)
**Source validation:** `imported`

## When to use

- echo
- path_traversal
- Unknown

## Steps

### 1. Escaping

Using \something\ we get command injection. Running \ls\ we can see index.php in the current directory. We can cat it out!:

```bash
?~\\\\]/', $to_echo)
     ) {
         print "Hey mate, you seem to be using some characters that makes me wanna throw it back in your face >:(";
     } elseif ($to_echo == "cat") {
         print "Meowwww... Well you asked for a cat didn't you? That's the best impression you're gonna get :/";
     } elseif (strlen($to_echo) > 15) {
         print "Man that's a mouthful to echo, what even?";
     } else {
         system($cmd);
     }
 } else {
     print "Alright, what would you have me say?";
 }
  ?>
```

**Expected:** `cat index.php`

### 2. Exploitation

Now we can have a look at the parent directory: How can we read flag.txt? From the source code we know that our input must be under smaller or equal to 15 characters. So the following doesn't work (and I tried it all): Documented artifact: less ../flag.txt more ../flag.txt cat ../flag.txt nl ../flag.txt

**Expected:** `ls ../`

### 3. Exploitation (command 2)

Now we can have a look at the parent directory: How can we read flag.txt? From the source code we know that our input must be under smaller or equal to 15 characters. So the following doesn't work (and I tried it all): Documented artifact: `< ../flag.txt` <REDACTED_FLAG>

**Expected:** `ls ../`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

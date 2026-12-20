---
id: challenge-objective-4-recover-the-web-ring-3defbc
name: OBJECTIVE 4 - Recover the Web Ring
description: Stare into Glamtariel’s fountain and see if you can find the ring! What is the filename of the ring she presents you? Talk to Hal Tandybuck in the Web Ring for hints.
category: web
triggers: [objective 4 - recover the web ring, xxe, sans holiday hack challenge 2022, objective, recover, web, ring]
tools: [burpsuite, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2022-0e917373c47c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 4 - Recover the Web Ring

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2022-0e917373c47c.json` (`TECH-71E318ACF9F027F7`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 4 - Recover the Web Ring
- xxe
- SANS Holiday Hack Challenge 2022

## Steps

### 1. PROCEDURE :

Based on the hints we are given for this objective it looks like we’re going to need to use XML injection to crack this. We are presented with an image of Glamtariel and one of her fountain and a number of objects we can drag onto either one of them. For every item we drag the fountain and Glamtariel give us some information – some of the words are in CAPS and one of the hints seems to indicate that we should pay special attention to these words: PATH, TRAFFIC FLIES, TAMPER, APP , TYPE, SIMPLE F

```bash
/static/css/
/static/images/
/static/js
```

**Expected:** we see that the site is using json to format its messages.

### 2. PROCEDURE : (command 2)

Based on the hints we are given for this objective it looks like we’re going to need to use XML injection to crack this. We are presented with an image of Glamtariel and one of her fountain and a number of objects we can drag onto either one of them. For every item we drag the fountain and Glamtariel give us some information – some of the words are in CAPS and one of the hints seems to indicate that we should pay special attention to these words: PATH, TRAFFIC FLIES, TAMPER, APP , TYPE, SIMPLE F Documented artifact: ]> &ent; xml princess

**Expected:** we see that the site is using json to format its messages.

### 3. Silverring.txt:

Now things are surely getting interesting – there’s a fifth ring which is set to be deleted – maybe we can have a peek into goldring_to_be_deleted.txt using the same XXE method...

**Expected:** "appResp": "I'd so love to add that silver ring to my collection, but what's this? Someone has defiled my red ring! Click it out of the way please!.^Can't say that looks good. Someone has been up to no good. Probably that miserable Grinchum!", "droppedOn": "none", "visit":"static/images/x_phial_pholder_2022/redring-supersupersecret928164.png,267px,127px"

### 4. Goldring_to_be_deleted.txt:

"Hmmm, and I thought you wanted me to take a look at that pretty silver ring, but instead, you've made a pretty bold REQuest. That's ok, but even if I knew anything about such things, I'd only use a secret TYPE of tongue to discuss them.^She's definitely hiding something.", This is quite a cryptic message, but so far this objective has shown that looking at the words in CAPS helps point in the right direction. In this case we have REQTYPE. After spending hours hammering away at this objective – Documented artifact: ]> - &ent; - xml + img1 + &ent; princess

**Expected:** "appResp": "No, really I couldn't. Really? I can have the beautiful silver ring? I shouldn't, but if you insist, I accept! In return, behold, one of Kringle's golden rings! Grinchum dropped this one nearby. Makes one wonder how 'precious' it really was to him. Though I haven't touched it myself, I've been keeping it safe until someone trustworthy such as yourself came along. Congratulations!^Wow, I have never seen that before! She must really trust you!", "droppedOn": "none", "visit":"static/ima

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

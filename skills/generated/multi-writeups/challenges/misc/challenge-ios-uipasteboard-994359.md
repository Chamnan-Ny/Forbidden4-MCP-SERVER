---
id: challenge-ios-uipasteboard-994359
name: ios uipasteboard
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. {% embed url="https://websec.nl/" %} Data sharing within and across applications 
category: misc
triggers: [ios uipasteboard, general, unknown, ios, uipasteboard]
tools: [strings]
artifacts: [.log]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-7dc9a8ddfcca
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# ios uipasteboard

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-7dc9a8ddfcca.json` (`TECH-554400D13F0C47BC`)
**Source validation:** `imported`

## When to use

- ios uipasteboard
- general
- Unknown

## Steps

### 1. Dynamic Analysis

Dynamic analysis involves hooking or tracing specific methods: Monitor generalPasteboard for system-wide usage. Trace pasteboardWithName:create: and pasteboardWithUniqueName for custom implementations. Observe deprecated setPersistent: method calls to check for persistence settings. Key details to monitor include: Pasteboard names and contents (for instance, checking for strings, URLs, images). Number of items and data types present, leveraging standard and custom data type checks. Expiry and lo

```bash
const UIPasteboard = ObjC.classes.UIPasteboard;
const Pasteboard = UIPasteboard.generalPasteboard();
var items = "";
var count = Pasteboard.changeCount().toString();

setInterval(function () {
  const currentCount = Pasteboard.changeCount().toString();
  const currentItems = Pasteboard.items().toString();

  if (currentCount === count) { return; }

  items = currentItems;
  count = currentCount;

  console.log('[* Pasteboard changed] count: ' + count +
  ' hasStrings: ' + Pasteboard.hasStrings().toString() +
  ' hasURLs: ' + Pasteboard.hasURLs().toString() +
  ' hasImages: ' + Pasteboard.hasImages().toString());
  console.log(items);

}, 1000 * 5);
```

**Expected:** outputs the new data.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

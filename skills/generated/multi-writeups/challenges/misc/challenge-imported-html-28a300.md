---
id: challenge-imported-html-28a300
name: Imported HTML (7c03bf)
description: Public write-up for Imported HTML.
category: misc
triggers: [imported html, general, unknown, imported, html]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-85d7e30d13ba
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Imported HTML

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-85d7e30d13ba.json` (`TECH-66B428E0191429BC`)
**Source validation:** `imported`

## When to use

- Imported HTML
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
// Code that will try ${guess} as flag (need rest of the server code
app.get('/guessing', function(req, res) {
 let guess = req.query.guess
 let page = `

hello2

`
 res.send(page)
});
```

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: hello

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

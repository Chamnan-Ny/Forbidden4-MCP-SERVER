---
id: challenge-sal-logic-analysis-de4e8d
name: sal logic analysis
description: Saleae's Logic Analyzer is a tool for hardware analysis. Download Logic 2 and start it. In the analyzer, click "Open a capture" and select the target file such as ".sal". Open "Analyzer" tab on the right of the windows and click on the "Async Serial". The dialog opens, then configure some value e.g. Bit Rate. And click save button. After configuration, we can see the data analyzed in the Data section. Click the terminal icon then we can see what data was transmitted. To add another Async Serial analyer, click the “+” icon on the right of the Analyzers header.
category: pwn
triggers: [sal logic analysis, general, unknown, sal, logic, analysis]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-749a4cacab88
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# sal logic analysis

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-749a4cacab88.json` (`TECH-331F777AFB2555B8`)
**Source validation:** `imported`

## When to use

- sal logic analysis
- general
- Unknown

## Steps

### 1. Analysis

Saleae's Logic Analyzer is a tool for hardware analysis. Download Logic 2 and start it. In the analyzer, click "Open a capture" and select the target file such as ".sal". Open "Analyzer" tab on the right of the windows and click on the "Async Serial". The dialog opens, then configure some value e.g. Bit Rate. And click save button. After configuration, we can see the data analyzed in the Data section. Click the terminal icon then we can see what data was transmitted. To add another Async Serial

```bash
chmod +x ./Logic-x.x.x-master.AppImage
./Logic-x.x.x-master.AppImage
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

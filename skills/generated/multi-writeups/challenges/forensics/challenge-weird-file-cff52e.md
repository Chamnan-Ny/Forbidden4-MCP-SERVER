---
id: challenge-weird-file-cff52e
name: Weird File
description: After clicking the link a Word document weird.docm is downloaded. Now a little known fact (for some), almost everything that is MS proprietary is just XML and zip (some of you might be pulling your hair, but hey... I think the description works). So what could we do with this? Sure, you could just run file, binwalk and strings. Or! Just use 7z (you can even download it for WIndows). So what did we extract?
category: forensics
triggers: [weird file, general, unknown, weird, file]
tools: [python, strings, file, binwalk]
artifacts: [.xml]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-910f3d9b93d2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Weird File

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-910f3d9b93d2.json` (`TECH-14C91B4F9B9B8F4C`)
**Source validation:** `imported`

## When to use

- Weird File
- general
- Unknown

## Steps

### 1. Word document

After clicking the link a Word document weird.docm is downloaded. Now a little known fact (for some), almost everything that is MS proprietary is just XML and zip (some of you might be pulling your hair, but hey... I think the description works). So what could we do with this? Sure, you could just run file, binwalk and strings. Or! Just use 7z (you can even download it for WIndows). So what did we extract?

```bash
7z x weird.docm
```

### 2. Word document (command 2)

After clicking the link a Word document weird.docm is downloaded. Now a little known fact (for some), almost everything that is MS proprietary is just XML and zip (some of you might be pulling your hair, but hey... I think the description works). So what could we do with this? Sure, you could just run file, binwalk and strings. Or! Just use 7z (you can even download it for WIndows). So what did we extract?

```bash
ls
'[Content_Types].xml'   customXml   docProps   _rels   weird.docm   word
```

### 3. Finding the weird stuff

In word, powerpoint and other documents you can use macros. This allows evil leet h4x0rs to embed code in your word document that will execute (unless you have macros switched off, which you should!). Maybe this is the case here as well?

```bash
ls *
'[Content_Types].xml'   weird.docm

customXml:
item1.xml  itemProps1.xml  _rels

docProps:
app.xml  core.xml

_rels:

word:
document.xml  fontTable.xml  _rels  settings.xml  styles.xml  theme  vbaData.xml  vbaProject.bin  webSettings.xml
```

### 4. Finding the weird stuff (command 2)

In word, powerpoint and other documents you can use macros. This allows evil leet h4x0rs to embed code in your word document that will execute (unless you have macros switched off, which you should!). Maybe this is the case here as well?

```bash
strings vbaProject.bin
%RL9
Macros can run any program
Title
world!
some text
llow
Couldn't run python script!
Ret_Val = Shell("python -c 'print(\"cGljb0NURnttNGNyMHNfcl9kNG5nM3IwdXN9\")'" & " " & Args, vbNormalFocus)
Attribut
e VB_Nam
e = "Thi
sDocumen
1Normal.
...
...
...
```

## Placeholders to review

`RL9`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

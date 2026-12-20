---
id: challenge-json-net-deserialization-7860f0
name: json net deserialization
description: We can decompile .dll files using ILSpy in Windows. If you like to use ILSpy in Linux, use AvaloniaILSpy. If the application uses “JsonConvert.DeserializeObject” function, we can abuse JSON object and execute arbitrary code or read local files.
category: pwn
triggers: [json net deserialization, general, unknown, json, net, deserialization]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-46be0d232621
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# json net deserialization

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-46be0d232621.json` (`TECH-9E8740900532A05B`)
**Source validation:** `imported`

## When to use

- json net deserialization
- general
- Unknown

## Steps

### 1. Investigation

We can decompile .dll files using ILSpy in Windows. If you like to use ILSpy in Linux, use AvaloniaILSpy. If the application uses “JsonConvert.DeserializeObject” function, we can abuse JSON object and execute arbitrary code or read local files. Documented artifact: json = JsonConvert.DeserializeObject(json);

### 2. Exploitation

We can give the Json value to the “JsonConvert.DeserializeObject(json)” with a reserved key ($type). The format is as follow. The value of $type is a string that contains the assembly-qualified name of the .NET type to be deserialized. Documented artifact: { "$type": "., ", "": "" }

### 3. LFI

If the application has the method that reads file, we can use this method and read desired files by abusing JSON oject to deserialize. For example, the application has "ReadFile" method in the "File" class so we can use it to read local files. Documented artifact: { "$type": "Example.File, example", "ReadFile": "../../../../etc/passwd" }

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

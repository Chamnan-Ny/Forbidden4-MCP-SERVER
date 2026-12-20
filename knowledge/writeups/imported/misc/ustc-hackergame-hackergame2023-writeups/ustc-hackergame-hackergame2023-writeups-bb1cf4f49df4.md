# JSON ⊂ YAML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D0B74C0ECCE18CA`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/cvhc/JSON_⊂_YAML.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/cvhc/JSON_⊂_YAML.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

发现 JSON 和 YAML 库对重复的 key 处理方式不一样： 其实 YAML 1.2 说了新版本的一个目标是“making YAML a strict superset of JSON.” 可 JSON 没有禁止 duplicated keys，标准的用词是“should be unique”。感觉这个例子只是 YAML 懒得兼容一个 JSON 中允许但没有实际意义的行为。

## Concept

发现 JSON 和 YAML 库对重复的 key 处理方式不一样： 其实 YAML 1.2 说了新版本的一个目标是“making YAML a strict superset of JSON.” 可 JSON 没有禁止 duplicated keys，标准的用词是“should be unique”。感觉这个例子只是 YAML 懒得兼容一个 JSON 中允许但没有实际意义的行为。

## Objective

Reproduce the documented solution for JSON ⊂ YAML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- JSON ⊄ YAML 1.1
- JSON ⊄ YAML 1.2

## Phases

### analysis: JSON ⊄ YAML 1.1

利用的浮点数解析的差异：

Documented artifact:
>>> json.loads('1e13')
10000000000000.0
>>> yaml.safe_load('1e13')
'1e13'
>>> json.loads('Infinity')
inf
>>> yaml.safe_load('Infinity')
'Infinity'

### analysis: JSON ⊄ YAML 1.2

发现 JSON 和 YAML 库对重复的 key 处理方式不一样： 其实 YAML 1.2 说了新版本的一个目标是“making YAML a strict superset of JSON.” 可 JSON 没有禁止 duplicated keys，标准的用词是“should be unique”。感觉这个例子只是 YAML 懒得兼容一个 JSON 中允许但没有实际意义的行为。

**Expected:** >>> json.loads('{"b": 1, "b": 2}')
{'b': 2}
>>> ruamel.yaml.safe_load('{"b": 1, "b": 2}')
Traceback (most recent call last):
......
found duplicate key "b" with value "2" (original value: "1")
......

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/cvhc/JSON_⊂_YAML.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/cvhc/JSON_⊂_YAML.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

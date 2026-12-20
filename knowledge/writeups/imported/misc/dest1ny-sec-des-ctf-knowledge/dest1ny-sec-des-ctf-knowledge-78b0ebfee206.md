# 2026山东省赛总决赛 Misc1-智能体配置分析

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C321DA332403F336`
> Repository: Dest1ny-Sec/Des-CTF-Knowledge
> Original path: CTF大赛WP集合/articles/2026山东省赛总决赛_Misc1_智能体配置分析.full.md
> Source: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/CTF大赛WP集合/articles/2026山东省赛总决赛_Misc1_智能体配置分析.full.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF大赛WP集合
**Difficulty:** 

## Description

原始内容是纯 ASCII，没有 PDF/PNG 之类文件头： 开头 ewogIC 是 base64 里 {\n （大括号 + 换行 + 两空格）的典型特征 —— JSON 缩进格式被 base64 编码后的固定前缀。

## Concept

原始内容是纯 ASCII，没有 PDF/PNG 之类文件头： 开头 ewogIC 是 base64 里 {\n （大括号 + 换行 + 两空格）的典型特征 —— JSON 缩进格式被 base64 编码后的固定前缀。

## Objective

Reproduce the documented solution for 2026山东省赛总决赛 Misc1-智能体配置分析 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. 识别编码
- 2. 解码
- 2. 解码 (command 2)
- 3. 取 flag

## Tools

python, docker

## Phases

### analysis: 1. 识别编码

原始内容是纯 ASCII，没有 PDF/PNG 之类文件头： 开头 ewogIC 是 base64 里 {\n （大括号 + 换行 + 两空格）的典型特征 —— JSON 缩进格式被 base64 编码后的固定前缀。

**Expected:** ewogICJtb2RlbCI6ICJsb2NhbC1jaGF0IiwKICAiZW5kcG9pbnQiOiAiaHR0cDovLzEyNy4wLjAuMTo4MDgwL3YxIiwKICAiYXBpa2V5IjogImZsYWd7YXM2ZGhnZXN4emFvbzR3dXFpamt2dW1uZ2...

### analysis: 2. 解码

得到：

```bash
base64 -d transfer.txt
```

### analysis: 2. 解码 (command 2)

得到：

Documented artifact:
{
  "model": "local-chat",
  "endpoint": "http://127.0.0.1:8080/v1",
  "apikey": "<REDACTED_FLAG>",
  "timeout": 60,
  "stream": true
}

### flag_recovery: 3. 取 flag

apikey 字段的值即 flag：

Documented artifact:
<REDACTED_FLAG>

### analysis: 一句话复现

Perform the documented 一句话复现 step.

```bash
base64 -d transfer.txt | python3 -c "import json,sys; print(json.load(sys.stdin)['apikey'])"
```

## Source

- Repository: `Dest1ny-Sec/Des-CTF-Knowledge`
- Path: `CTF大赛WP集合/articles/2026山东省赛总决赛_Misc1_智能体配置分析.full.md`
- Commit: `f10349b4800ec704f7b2514618bc20ea97da5119`
- URL: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/CTF大赛WP集合/articles/2026山东省赛总决赛_Misc1_智能体配置分析.full.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

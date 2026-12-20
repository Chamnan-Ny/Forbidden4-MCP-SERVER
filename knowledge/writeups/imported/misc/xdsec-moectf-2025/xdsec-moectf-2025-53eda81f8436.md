# PyJail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CE4623035EAD2D97`
> Repository: XDSEC/MoeCTF_2025
> Original path: challenges/Misc/pyjail/README.md
> Source: https://github.com/XDSEC/MoeCTF_2025/blob/da9e708029f4666da270064c5776ddd29c61dd6f/challenges/Misc/pyjail/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** MoeCTF 2025
**Difficulty:** 

## Description

每个题目目录（0-6）都包含独立的 Docker 环境配置，部署方式如下： 进入对应题目目录，使用 Docker 构建并运行：

## Concept

每个题目目录（0-6）都包含独立的 Docker 环境配置，部署方式如下： 进入对应题目目录，使用 Docker 构建并运行：

## Objective

Reproduce the documented solution for PyJail and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目部署方式

## Tools

docker

## Phases

### analysis: 题目部署方式

每个题目目录（0-6）都包含独立的 Docker 环境配置，部署方式如下： 进入对应题目目录，使用 Docker 构建并运行：

```bash
cd 0  # 以 Pyjail 0 为例
docker build -t pyjail-0 .
docker run -d -p 9000:9999 --name pyjail-0 pyjail-0
```

## Source

- Repository: `XDSEC/MoeCTF_2025`
- Path: `challenges/Misc/pyjail/README.md`
- Commit: `da9e708029f4666da270064c5776ddd29c61dd6f`
- URL: https://github.com/XDSEC/MoeCTF_2025/blob/da9e708029f4666da270064c5776ddd29c61dd6f/challenges/Misc/pyjail/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

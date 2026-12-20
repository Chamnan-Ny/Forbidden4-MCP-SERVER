# 博丽神社的御神签

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C0B34F7F0A7F057E`
> Repository: XDSEC/miniLCTF_2026
> Original path: Challenges/Web/博丽神社的御神签/README.md
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/Web/博丽神社的御神签/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

最近来博丽神社抽签的人很多，香火钱却依旧寥寥无几。博丽灵梦为了节省人工成本，接受了“河童重工”的最新技术提案，上线了一套全自动的云端抽签系统。这套系统不仅能自动吐出御神签，还配备了“新一代河童数据库”和后台管理界面，方便灵梦足不出户就能修改签文。 然而，河童们的代码一如既往地存在“特性”。系统刚一上线，路过的雾雨魔理沙似乎就发现了一些有趣的入口。 提示：Flag 位于 /tmp 文件夹下。

## Concept

最近来博丽神社抽签的人很多，香火钱却依旧寥寥无几。博丽灵梦为了节省人工成本，接受了“河童重工”的最新技术提案，上线了一套全自动的云端抽签系统。这套系统不仅能自动吐出御神签，还配备了“新一代河童数据库”和后台管理界面，方便灵梦足不出户就能修改签文。 然而，河童们的代码一如既往地存在“特性”。系统刚一上线，路过的雾雨魔理沙似乎就发现了一些有趣的入口。 提示：Flag 位于 /tmp 文件夹下。

## Objective

Reproduce the documented solution for 博丽神社的御神签 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 启动方式

## Tools

docker

## Phases

### analysis: 启动方式

启动后访问：

```bash
docker compose up --build
```

**Expected:** http://127.0.0.1:5000

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `Challenges/Web/博丽神社的御神签/README.md`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/Web/博丽神社的御神签/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

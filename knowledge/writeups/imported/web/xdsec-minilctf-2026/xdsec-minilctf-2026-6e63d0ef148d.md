# EzOmniProbe

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7E61D6BD2FB93782`
> Repository: XDSEC/miniLCTF_2026
> Original path: OfficialWriteups/web/EzOmniProbe/EzOmniProbe.md
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/web/EzOmniProbe/EzOmniProbe.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

这一题起手其实没有太多花活，先把首页打开，把前端 JS 和页面请求扫一遍。 能比较直接看到或者顺着页面行为摸到的接口，主要就是： GET /api/me GET /api/stats POST /api/verify POST /api/run GET /api/run?cursor=N 先访问： 这一请求最重要的不是响应体，而是响应头里的： 这一步非常关键。 因为后面不管是竞态、提权，还是读 /api/run 的回显，全部都绑在这个会话上。 如果你每次都让服务端重新给你发一个新 sid，那后面很多行为你连“是不是同一个人”都追不稳。 所以这题起手第一件事不是爆破，不是扫隐藏路由，而是： 先固定好自己的 X-Session-Id，让后续所有请求都在同一个 session 里跑。 固定好 session 以后，下一步看： 这个接口会给出类似 last_verify_activity 一类的状态信息。 这种字段在正常业务里其实挺怪的，因为它不像是给普通用户看的，更像是在告诉你： 后台还有个东西在按固定频率持续跑。 再结合： 这个接口本身的语义又不像“同步校验成功就直接升权”的风格，所以可以判断： 1. 外部请求可能只是把自己放进一个待验证状态 2. 后面还有另一个固定节奏的内部请求，会来处理这个状态 3. 只有这两个动作在时间上撞到一起，权限才会真的变化 也就是说，这题前半段大概率不是传统认证逻辑，而是 race condition。 做法其实很简单粗暴： 1. 先拿一个固定的 sid 2. 多线程高频去打： 3. 同时不断轮询： 4. 直到 role 从 guest 变成 admin 拿到 admin 以后，再进一步扫描可以发现两个隐藏路由： /admin/debug/source直接暴露了源码 把源码读出来以后，很快就能看到 /api/run 的核心逻辑： 这段代码第一眼看过去，会先注意到几层限制： 1. 代码长度限制 255 2. 正则黑名单： then constructor process require eval catch 3. AST 常量折叠检查 4. 真

## Concept

这一题起手其实没有太多花活，先把首页打开，把前端 JS 和页面请求扫一遍。 能比较直接看到或者顺着页面行为摸到的接口，主要就是： GET /api/me GET /api/stats POST /api/verify POST /api/run GET /api/run?cursor=N 先访问： 这一请求最重要的不是响应体，而是响应头里的： 这一步非常关键。 因为后面不管是竞态、提权，还是读 /api/run 的回显，全部都绑在这个会话上。 如果你每次都让服务端重新给你发一个新 sid，那后面很多行为你连“是不是同一个人”都追不稳。 所以这题起手第一件事不是爆破，不是扫隐藏路由，而是： 先固定好自己的 X-Session-Id，让后续所有请求都在同一个 session 里跑。 固定好 session 以后，下一步看： 这个接口会给出类似 last_verify_activity 一类的状态信息。 这种字段在正常业务里其实挺怪的，因为它不像是给普通用户看的，更像是在告诉你： 后台还有个东西在按固定频率持续跑。 再结合： 这个接口本身的语义又不像“同步校验成功就直接升权”的风格，所以可以判断： 1. 外部请求可能只是把自己放进一个待验证状态 2. 后面还有另一个固定节奏的内部请求，会来处理这个状态 3. 只有这两个动作在时间上撞到一起，权限才会真的变化 也就是说，这题前半段大概率不是传统认证逻辑，而是 race condition。 做法其实很简单粗暴： 1. 先拿一个固定的 sid 2. 多线程高频去打： 3. 同时不断轮询： 4. 直到 role 从 guest 变成 admin 拿到 admin 以后，再进一步扫描可以发现两个隐藏路由： /admin/debug/source直接暴露了源码 把源码读出来以后，很快就能看到 /api/run 的核心逻辑： 这段代码第一眼看过去，会先注意到几层限制： 1. 代码长度限制 255 2. 正则黑名单： then constructor process require eval catch 3. AST 常量折叠检查 4. 真

## Objective

Reproduce the documented solution for EzOmniProbe and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
GET /api/me

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** X-Session-Id

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
GET /api/stats

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
POST /api/verify

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
POST /api/verify

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
GET /api/me

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `OfficialWriteups/web/EzOmniProbe/EzOmniProbe.md`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/web/EzOmniProbe/EzOmniProbe.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Bumblebee

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B4C854485C045308`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Sherlocks/Bumblebee/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Bumblebee/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

外部承包商的用户名是什么？ 在数据库的 phpbb_users 中就可以找到 apoole1 Login Username: Password: <REDACTED_SECRET> me Hide my online status this session &nbsp; {target_ip}

## Concept

外部承包商的用户名是什么？ 在数据库的 phpbb_users 中就可以找到 apoole1 Login Username: Password: <REDACTED_SECRET> me Hide my online status this session &nbsp; {target_ip}

## Objective

Reproduce the documented solution for Bumblebee and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 1
- Task 1 (command 2)
- Task 1 (command 3)

## Tools

sherlock

## Phases

### analysis: Task 1

外部承包商的用户名是什么？ 在数据库的 phpbb_users 中就可以找到 apoole1 Login Username: Password: <REDACTED_SECRET> me Hide my online status this session &nbsp; {target_ip}

Documented artifact:
## Task 2

> 承包商用来创建其账户的 IP 地址是什么？

同样也在上题的数据库中

**Expected:** 前面已经确定承包商的 ip 为 `{target_ip}`，那么 `{target_ip}` 就是管理员用户的 ip，在 `access.log` 中可以找到 `user-agent`
...
可以断定这一条就是承包商将自己的账户添加进管理员组的记录

### analysis: Task 1 (command 2)

外部承包商的用户名是什么？ 在数据库的 phpbb_users 中就可以找到 apoole1 Login Username: Password: <REDACTED_SECRET> me Hide my online status this session &nbsp; {target_ip}

Documented artifact:
## Task 3

> 承包商制作的恶意帖子的 post_id 是什么？

在数据库的 `phpbb_posts` 中就可以找到

**Expected:** 前面已经确定承包商的 ip 为 `{target_ip}`，那么 `{target_ip}` 就是管理员用户的 ip，在 `access.log` 中可以找到 `user-agent`
...
可以断定这一条就是承包商将自己的账户添加进管理员组的记录

### analysis: Task 1 (command 3)

外部承包商的用户名是什么？ 在数据库的 phpbb_users 中就可以找到 apoole1 Login Username: Password: <REDACTED_SECRET> me Hide my online status this session &nbsp; {target_ip}

Documented artifact:
## Task 4

> 凭证窃取器发送数据的完整 URI 是什么？

在上一题的数据库中，查看承包商发布的贴子，即可发现

**Expected:** 前面已经确定承包商的 ip 为 `{target_ip}`，那么 `{target_ip}` 就是管理员用户的 ip，在 `access.log` 中可以找到 `user-agent`
...
可以断定这一条就是承包商将自己的账户添加进管理员组的记录

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Sherlocks/Bumblebee/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Bumblebee/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

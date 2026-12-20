# Hello-CTF 消息收集器

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7CB556CA04F2C9AF`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: collector/README.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/collector/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hello CTF
**Difficulty:** 

## Description

消息持久化在 ./data/messages.json，容器重启不丢。更新代码后 docker compose up -d --build 即可。

## Concept

消息持久化在 ./data/messages.json，容器重启不丢。更新代码后 docker compose up -d --build 即可。

## Objective

Reproduce the documented solution for Hello-CTF 消息收集器 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Docker（推荐）
- 裸机
- 面板侧配置

## Tools

python, docker

## Phases

### analysis: Docker（推荐）

消息持久化在 ./data/messages.json，容器重启不丢。更新代码后 docker compose up -d --build 即可。

```bash
cd collector
echo "COLLECTOR_TOKEN=一串足够长的随机串" > .env
docker compose up -d --build
```

### analysis: 裸机

零依赖（Python 3 标准库）： 可选环境变量：COLLECTOR_PORT（默认 9100）、COLLECTOR_FILE（消息存储路径， 容器内默认 /data/messages.json，裸机默认同目录 messages.json）、 COLLECTOR_PUSH_URL（Server酱³ 推送地址， 形如 https://.push.ft07.com/send/.send，设置后新留言实时推送到手机， 推送失败不影响提交）。 建议前面套一层 Caddy/Nginx 上 HTTPS。

```bash
export COLLECTOR_TOKEN=一串足够长的随机串   # 必填，管理接口令牌
python3 app.py                              # 默认 0.0.0.0:9100
```

### analysis: 面板侧配置

在管理面板 admin/config.json 填： 网站侧 docs/submit_event.html 的推送地址指向本收集器的 /api/submit。

Documented artifact:
"inbox_url": "https://你的公网域名或IP:9100",
"inbox_token": "与 COLLECTOR_TOKEN 相同的值"

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `collector/README.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/collector/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

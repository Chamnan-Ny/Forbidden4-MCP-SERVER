# LilCTF 2025 赛题源代码及官方题解

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C960BE23ECE775D9`
> Repository: Lil-House/LilCTF-2025
> Original path: challenges/README.md
> Source: https://github.com/Lil-House/LilCTF-2025/blob/edc97b93dfd2835a3de33409556141894865a0f8/challenges/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** LilCTF 2025
**Difficulty:** 

## Description

LilCTF 所有容器题目通过 GitHub Actions 构建，每次代码 push 时自动触发构建，并推送到 GitHub 容器注册表和阿里云容器注册表（ACR）。现已在 ACR 上公开赛时使用的镜像，版本 tag 为 latest。 镜像地址请在各题目文件夹中的 challenge.yaml 中查看。 可在启动容器时传入 LILCTF_FLAG 或 A1CTF_FLAG 或 GZCTF_FLAG 或 FLAG 环境变量来设置容器的 flag。

## Concept

LilCTF 所有容器题目通过 GitHub Actions 构建，每次代码 push 时自动触发构建，并推送到 GitHub 容器注册表和阿里云容器注册表（ACR）。现已在 ACR 上公开赛时使用的镜像，版本 tag 为 latest。 镜像地址请在各题目文件夹中的 challenge.yaml 中查看。 可在启动容器时传入 LILCTF_FLAG 或 A1CTF_FLAG 或 GZCTF_FLAG 或 FLAG 环境变量来设置容器的 flag。

## Objective

Reproduce the documented solution for LilCTF 2025 赛题源代码及官方题解 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 已构建镜像

## Tools

docker

## Phases

### analysis: 已构建镜像

LilCTF 所有容器题目通过 GitHub Actions 构建，每次代码 push 时自动触发构建，并推送到 GitHub 容器注册表和阿里云容器注册表（ACR）。现已在 ACR 上公开赛时使用的镜像，版本 tag 为 latest。 镜像地址请在各题目文件夹中的 challenge.yaml 中查看。 可在启动容器时传入 LILCTF_FLAG 或 A1CTF_FLAG 或 GZCTF_FLAG 或 FLAG 环境变量来设置容器的 flag。

```bash
docker pull 镜像地址
docker run -d -e 'FLAG=<REDACTED_FLAG>' -p 宿主机端口:容器内端口 镜像地址
```

## Source

- Repository: `Lil-House/LilCTF-2025`
- Path: `challenges/README.md`
- Commit: `edc97b93dfd2835a3de33409556141894865a0f8`
- URL: https://github.com/Lil-House/LilCTF-2025/blob/edc97b93dfd2835a3de33409556141894865a0f8/challenges/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

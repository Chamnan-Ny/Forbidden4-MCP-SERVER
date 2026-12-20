# web misconf 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-26E1A6B90050A9AE`
> Repository: korkeep/CTF
> Original path: level1/web-misconf-1/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/web-misconf-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF
**Difficulty:** 

## Description

문제 URL: https://dreamhack.io/wargame/challenges/45 기본 설정을 사용한 서비스입니다. 로그인한 후 Organization에 플래그를 설정해 놓았습니다.

## Concept

문제 URL: https://dreamhack.io/wargame/challenges/45 기본 설정을 사용한 서비스입니다. 로그인한 후 Organization에 플래그를 설정해 놓았습니다.

## Objective

Reproduce the documented solution for web misconf 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve

## Phases

### exploitation: Solve

1. defaults.ini파일 내용을 확인하여 admin 계정으로 로그인 2. http://host1.dreamhack.games:22142/admin/settings에서 org_name 값 확인

```bash
<REDACTED_FLAG>
```

**Expected:** #################################### Security ############################
[security]
# disable creation of admin user on first start of grafana
disable_initial_admin_creation = false

# default admin user, created on startup
admin_user = admin

# default admin password, can be changed before first start of grafana, or in profile settings
admin_password = admin

## Source

- Repository: `korkeep/CTF`
- Path: `level1/web-misconf-1/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/web-misconf-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

---
id: challenge-deficient-0aea31
name: Deficient
description: !/usr/bin/env python3 import flask import yaml from flask import request import base64 app = flask.Flask(name) app.config["DEBUG"] = False @app.route('/', methods=['GET']) def home(): return "Archiveinternal API." @app.route('/search', methods=['GET']) def search(): para = request.args data = para.get('yaml') d = base64.b64decode(data) de = yaml.unsafe_load(d) return de app.run('0.0.0.0')
category: web
triggers: [deficient, deserialization, ctf 11]
tools: [python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-34459d28dac1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Deficient

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-34459d28dac1.json` (`TECH-4C3B63C4FEF1B42F`)
**Source validation:** `imported`

## When to use

- Deficient
- deserialization
- CTF 11

## Steps

### 1. Python HTTP Server

!/usr/bin/env python3 import flask import yaml from flask import request import base64 app = flask.Flask(name) app.config["DEBUG"] = False @app.route('/', methods=['GET']) def home(): return "Archiveinternal API." @app.route('/search', methods=['GET']) def search(): para = request.args data = para.get('yaml') d = base64.b64decode(data) de = yaml.unsafe_load(d) return de app.run('0.0.0.0')

**Expected:** 打 Python 的 yaml 反序列化 [j0lt-github/python-deserialization-attack-payload-generator](https://github.com/j0lt-github/python-deserialization-attack-payload-generator) 或者

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

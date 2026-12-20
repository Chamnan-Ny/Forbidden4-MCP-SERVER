# Deficient

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4C3B63C4FEF1B42F`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Battlegrounds/Deficient.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Deficient.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `deserialization`
**Platform:** CTF 11
**Difficulty:** 

## Description

!/usr/bin/env python3 import flask import yaml from flask import request import base64 app = flask.Flask(name) app.config["DEBUG"] = False @app.route('/', methods=['GET']) def home(): return "Archiveinternal API." @app.route('/search', methods=['GET']) def search(): para = request.args data = para.get('yaml') d = base64.b64decode(data) de = yaml.unsafe_load(d) return de app.run('0.0.0.0')

## Concept

!/usr/bin/env python3 import flask import yaml from flask import request import base64 app = flask.Flask(name) app.config["DEBUG"] = False @app.route('/', methods=['GET']) def home(): return "Archiveinternal API." @app.route('/search', methods=['GET']) def search(): para = request.args data = para.get('yaml') d = base64.b64decode(data) de = yaml.unsafe_load(d) return de app.run('0.0.0.0')

## Objective

Reproduce the documented solution for Deficient and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Python HTTP Server

## Tools

python

## Phases

### analysis: Python HTTP Server

!/usr/bin/env python3 import flask import yaml from flask import request import base64 app = flask.Flask(name) app.config["DEBUG"] = False @app.route('/', methods=['GET']) def home(): return "Archiveinternal API." @app.route('/search', methods=['GET']) def search(): para = request.args data = para.get('yaml') d = base64.b64decode(data) de = yaml.unsafe_load(d) return de app.run('0.0.0.0')

**Expected:** 打 Python 的 yaml 反序列化

[j0lt-github/python-deserialization-attack-payload-generator](https://github.com/j0lt-github/python-deserialization-attack-payload-generator)

或者

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Battlegrounds/Deficient.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Deficient.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

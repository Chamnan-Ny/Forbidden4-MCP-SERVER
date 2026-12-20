# Summer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF2A322953BA32F3`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Battlegrounds/Summer.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Summer.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

!/usr/bin/python3 from app.app import app if name == 'main': app.run(host='0.0.0.0', port=5000) def get_date(fmt): proc = subprocess.Popen('date -d "14 FEB 2023" "+{}"'.format(fmt), shell=True, stdout=subprocess.PIPE) out = proc.stdout.read().decode('utf-8') return out from app.util import get_date web = Blueprint('web', name) @web.route('/') def index(): return render_template('index.html') @web.route('/release', methods=['GET']) def time(): if request.args.get('format'): fmt = request.args.get('format') date = get_date(fmt) return render_template('date.html',date=date) else: return redirect("/release?format=%25d%20%25h%20%25Y", code=302) from app.blueprints.routes import web from sassutils

## Concept

!/usr/bin/python3 from app.app import app if name == 'main': app.run(host='0.0.0.0', port=5000) def get_date(fmt): proc = subprocess.Popen('date -d "14 FEB 2023" "+{}"'.format(fmt), shell=True, stdout=subprocess.PIPE) out = proc.stdout.read().decode('utf-8') return out from app.util import get_date web = Blueprint('web', name) @web.route('/') def index(): return render_template('index.html') @web.route('/release', methods=['GET']) def time(): if request.args.get('format'): fmt = request.args.get('format') date = get_date(fmt) return render_template('date.html',date=date) else: return redirect("/release?format=%25d%20%25h%20%25Y", code=302) from app.blueprints.routes import web from sassutils

## Objective

Reproduce the documented solution for Summer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Port 5000 Python Server
- Port 5000 Python Server (command 2)
- Port 5000 Python Server (command 3)

## Tools

socat, python

## Phases

### analysis: Port 5000 Python Server

!/usr/bin/python3 from app.app import app if name == 'main': app.run(host='0.0.0.0', port=5000) def get_date(fmt): proc = subprocess.Popen('date -d "14 FEB 2023" "+{}"'.format(fmt), shell=True, stdout=subprocess.PIPE) out = proc.stdout.read().decode('utf-8') return out from app.util import get_date web = Blueprint('web', name) @web.route('/') def index(): return render_template('index.html') @web.route('/release', methods=['GET']) def time(): if request.args.get('format'): fmt = request.args.get

**Expected:** 兔子洞，这边控制 fmt 变量的值没有意义，不能实现 SSTI 和 RCE

## Port 1337 Pyjail

### analysis: Port 5000 Python Server (command 2)

!/usr/bin/python3 from app.app import app if name == 'main': app.run(host='0.0.0.0', port=5000) def get_date(fmt): proc = subprocess.Popen('date -d "14 FEB 2023" "+{}"'.format(fmt), shell=True, stdout=subprocess.PIPE) out = proc.stdout.read().decode('utf-8') return out from app.util import get_date web = Blueprint('web', name) @web.route('/') def index(): return render_template('index.html') @web.route('/release', methods=['GET']) def time(): if request.args.get('format'): fmt = request.args.get

**Expected:** 兔子洞，这边控制 fmt 变量的值没有意义，不能实现 SSTI 和 RCE

## Port 1337 Pyjail

### analysis: Port 5000 Python Server (command 3)

!/usr/bin/python3 from app.app import app if name == 'main': app.run(host='0.0.0.0', port=5000) def get_date(fmt): proc = subprocess.Popen('date -d "14 FEB 2023" "+{}"'.format(fmt), shell=True, stdout=subprocess.PIPE) out = proc.stdout.read().decode('utf-8') return out from app.util import get_date web = Blueprint('web', name) @web.route('/') def index(): return render_template('index.html') @web.route('/release', methods=['GET']) def time(): if request.args.get('format'): fmt = request.args.get

**Expected:** 兔子洞，这边控制 fmt 变量的值没有意义，不能实现 SSTI 和 RCE

## Port 1337 Pyjail

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Battlegrounds/Summer.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Summer.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

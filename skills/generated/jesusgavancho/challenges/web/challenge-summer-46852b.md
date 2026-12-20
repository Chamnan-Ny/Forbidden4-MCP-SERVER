---
id: challenge-summer-46852b
name: Summer
description: !/usr/bin/python3 from app.app import app if name == 'main': app.run(host='0.0.0.0', port=5000) def get_date(fmt): proc = subprocess.Popen('date -d "14 FEB 2023" "+{}"'.format(fmt), shell=True, stdout=subprocess.PIPE) out = proc.stdout.read().decode('utf-8') return out from app.util import get_date web = Blueprint('web', name) @web.route('/') def index(): return render_template('index.html') @web.route('/release', methods=['GET']) def time(): if request.args.get('format'): fmt = request.args.get('format') date = get_date(fmt) return render_template('date.html',date=date) else: return redirect(
category: web
triggers: [summer, general, ctf 11]
tools: [socat, python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-79016aa85bb1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Summer

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-79016aa85bb1.json` (`TECH-AF2A322953BA32F3`)
**Source validation:** `imported`

## When to use

- Summer
- general
- CTF 11

## Steps

### 1. Port 5000 Python Server

!/usr/bin/python3 from app.app import app if name == 'main': app.run(host='0.0.0.0', port=5000) def get_date(fmt): proc = subprocess.Popen('date -d "14 FEB 2023" "+{}"'.format(fmt), shell=True, stdout=subprocess.PIPE) out = proc.stdout.read().decode('utf-8') return out from app.util import get_date web = Blueprint('web', name) @web.route('/') def index(): return render_template('index.html') @web.route('/release', methods=['GET']) def time(): if request.args.get('format'): fmt = request.args.get

**Expected:** 兔子洞，这边控制 fmt 变量的值没有意义，不能实现 SSTI 和 RCE ## Port 1337 Pyjail

### 2. Port 5000 Python Server (command 2)

!/usr/bin/python3 from app.app import app if name == 'main': app.run(host='0.0.0.0', port=5000) def get_date(fmt): proc = subprocess.Popen('date -d "14 FEB 2023" "+{}"'.format(fmt), shell=True, stdout=subprocess.PIPE) out = proc.stdout.read().decode('utf-8') return out from app.util import get_date web = Blueprint('web', name) @web.route('/') def index(): return render_template('index.html') @web.route('/release', methods=['GET']) def time(): if request.args.get('format'): fmt = request.args.get

**Expected:** 兔子洞，这边控制 fmt 变量的值没有意义，不能实现 SSTI 和 RCE ## Port 1337 Pyjail

### 3. Port 5000 Python Server (command 3)

!/usr/bin/python3 from app.app import app if name == 'main': app.run(host='0.0.0.0', port=5000) def get_date(fmt): proc = subprocess.Popen('date -d "14 FEB 2023" "+{}"'.format(fmt), shell=True, stdout=subprocess.PIPE) out = proc.stdout.read().decode('utf-8') return out from app.util import get_date web = Blueprint('web', name) @web.route('/') def index(): return render_template('index.html') @web.route('/release', methods=['GET']) def time(): if request.args.get('format'): fmt = request.args.get

**Expected:** 兔子洞，这边控制 fmt 变量的值没有意义，不能实现 SSTI 和 RCE ## Port 1337 Pyjail

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

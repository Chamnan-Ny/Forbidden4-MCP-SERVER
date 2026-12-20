---
id: challenge-python-internal-read-gadgets-cf1ec5
name: Python Internal Read Gadgets
description: Different vulnerabilities such as Python Format Strings or Class Pollution might allow you to read python internal data but won't allow you to execute code. Therefore, a pentester will need to make the most of these read permissions to obtain sensitive privileges and escalate the vulnerability.
category: web
triggers: [python internal read gadgets, path_traversal, unknown, python, internal, read, gadgets]
tools: [python, strings, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-64b96160bc72
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Python Internal Read Gadgets

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-64b96160bc72.json` (`TECH-720642107BD9E4E4`)
**Source validation:** `imported`

## When to use

- Python Internal Read Gadgets
- path_traversal
- Unknown

## Steps

### 1. Flask - Read secret key

The main page of a Flask application will probably have the app global object where this secret is configured. In this case it's possible to access this object just using any gadget to access global objects from the Bypass Python sandboxes page. In the case where the vulnerability is in a different python file, you need a gadget to traverse files to get to the main one to access the global object app.secret_key to change the Flask secret key and be able to escalate privileges knowing this key. A

```python
app = Flask(__name__, template_folder='templates')
app.secret_key = '(:secret:)'
```

### 2. Flask - Read secret key (command 2)

The main page of a Flask application will probably have the app global object where this secret is configured. In this case it's possible to access this object just using any gadget to access global objects from the Bypass Python sandboxes page. In the case where the vulnerability is in a different python file, you need a gadget to traverse files to get to the main one to access the global object app.secret_key to change the Flask secret key and be able to escalate privileges knowing this key. A

```python
__init__.__globals__.__loader__.__init__.__globals__.sys.modules.__main__.app.secret_key
```

### 3. Werkzeug - machine\_id and node uuid

Using these payload from this writeup you will be able to access the machine\_id and the uuid node, which are the main secrets you need to generate the Werkzeug pin you can use to access the python console in /console if the debug mode is enabled: {% hint style="warning" %} Note that you can get the servers local path to the app.py generating some error in the web page which will give you the path. {% endhint %} If the vulnerability is in a different python file, check the previous Flask trick t

**Expected:** {ua.__class__.__init__.__globals__[t].sys.modules[werkzeug.debug]._machine_id} {ua.__class__.__init__.__globals__[t].sys.modules[werkzeug.debug].uuid._node}

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

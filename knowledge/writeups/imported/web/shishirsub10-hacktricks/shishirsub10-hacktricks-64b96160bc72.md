# Python Internal Read Gadgets

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-720642107BD9E4E4`
> Repository: shishirsub10/hacktricks
> Original path: generic-methodologies-and-resources/python/python-internal-read-gadgets.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/python/python-internal-read-gadgets.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Different vulnerabilities such as Python Format Strings or Class Pollution might allow you to read python internal data but won't allow you to execute code. Therefore, a pentester will need to make the most of these read permissions to obtain sensitive privileges and escalate the vulnerability.

## Concept

Different vulnerabilities such as Python Format Strings or Class Pollution might allow you to read python internal data but won't allow you to execute code. Therefore, a pentester will need to make the most of these read permissions to obtain sensitive privileges and escalate the vulnerability.

## Objective

Reproduce the documented solution for Python Internal Read Gadgets and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flask - Read secret key
- Flask - Read secret key (command 2)
- Werkzeug - machine\_id and node uuid

## Tools

python, strings, file

## Phases

### analysis: Flask - Read secret key

The main page of a Flask application will probably have the app global object where this secret is configured. In this case it's possible to access this object just using any gadget to access global objects from the Bypass Python sandboxes page. In the case where the vulnerability is in a different python file, you need a gadget to traverse files to get to the main one to access the global object app.secret_key to change the Flask secret key and be able to escalate privileges knowing this key. A

```python
app = Flask(__name__, template_folder='templates')
app.secret_key = '(:secret:)'
```

### analysis: Flask - Read secret key (command 2)

The main page of a Flask application will probably have the app global object where this secret is configured. In this case it's possible to access this object just using any gadget to access global objects from the Bypass Python sandboxes page. In the case where the vulnerability is in a different python file, you need a gadget to traverse files to get to the main one to access the global object app.secret_key to change the Flask secret key and be able to escalate privileges knowing this key. A

```python
__init__.__globals__.__loader__.__init__.__globals__.sys.modules.__main__.app.secret_key
```

### analysis: Werkzeug - machine\_id and node uuid

Using these payload from this writeup you will be able to access the machine\_id and the uuid node, which are the main secrets you need to generate the Werkzeug pin you can use to access the python console in /console if the debug mode is enabled: {% hint style="warning" %} Note that you can get the servers local path to the app.py generating some error in the web page which will give you the path. {% endhint %} If the vulnerability is in a different python file, check the previous Flask trick t

**Expected:** {ua.__class__.__init__.__globals__[t].sys.modules[werkzeug.debug]._machine_id}
{ua.__class__.__init__.__globals__[t].sys.modules[werkzeug.debug].uuid._node}

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `generic-methodologies-and-resources/python/python-internal-read-gadgets.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/python/python-internal-read-gadgets.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

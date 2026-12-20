---
id: script-doc-pdfcrack-b05969
name: doc pdfcrack
description: !/usr/bin/python3 -*- encoding: utf-8 -*- Author: Vozec CTFlagger
category: misc
triggers: [doc pdfcrack, miscellaneous, python, doc, pdfcrack]
tools: [python, file, exiftool]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctflagger-c315a4156295
source_type: script
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# doc pdfcrack

> Converted from a script record. **Reference only:** this is
> challenge-specific exploit or analysis code. Keep `auto: false`
> and `trusted: false` unless it is reviewed and tested against a
> fixture.

**Source:** `jesusgavancho-ctflagger-c315a4156295.json` (`TECH-93BB870651BB4C92`)
**Source validation:** `imported`

## When to use

- doc pdfcrack
- miscellaneous
- Python

## Steps

### 1. Review the documented script

!/usr/bin/python3 -*- encoding: utf-8 -*- Author: Vozec CTFlagger

**Expected:** The script's inputs and assumptions match the target.

### 2. doc pdfcrack

Run the documented doc pdfcrack script with challenge-specific values.

```python
#!/usr/bin/python3
# -*- encoding: utf-8 -*-
# Author: Vozec
# CTFlagger

from utils.utils_func import Execmd
from os import path
import os

def help():
	config = {
		'type':{'doc':['.pdf']},
		'name':'PdfCrack'
	}
	return config

def scan(config):
	config_current = help()
	rockyou = "/usr/share/wordlists/rockyou.txt"

	path1 ,res = '%s/PdfCrack.txt'%config['env_dir'] , ''

	if(not path.exists(path1)):
		os.mkdir(path1)

	if('Document is password protected' in Execmd("exiftool %s"%config['path']).decode()):
		res = Execmd('pdfcrack --wordlist=%s %s | tee -a %s'%(rockyou,config['path'],path1))

	result_path = ''
	if(path.exists(path1)):
		result_path = '/%s/%s'%(config['hash'],path1.split('/')[-1])

	return {"type":"file","path":result_path,"content":res}
```

**Expected:** The script produces the documented output or exploit result.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

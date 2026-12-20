# doc pdfcrack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93BB870651BB4C92`
> Repository: jesusgavancho/CTFlagger
> Original path: app/modules/doc_pdfcrack.py
> Source: https://github.com/jesusgavancho/CTFlagger/blob/b48911a9dd775bfd8c70d651f95c0e8d27be5d45/app/modules/doc_pdfcrack.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTFlagger
**Difficulty:** 

## Description

!/usr/bin/python3 -*- encoding: utf-8 -*- Author: Vozec CTFlagger

## Concept

!/usr/bin/python3 -*- encoding: utf-8 -*- Author: Vozec CTFlagger

## Objective

Use the documented doc pdfcrack script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- doc pdfcrack
- miscellaneous
- Python

## Tools

python, file, exiftool

## Phases

### analysis: Review the documented script

!/usr/bin/python3 -*- encoding: utf-8 -*- Author: Vozec CTFlagger

**Expected:** The script's inputs and assumptions match the target.

### exploitation: doc pdfcrack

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

## Source

- Repository: `jesusgavancho/CTFlagger`
- Path: `app/modules/doc_pdfcrack.py`
- Commit: `b48911a9dd775bfd8c70d651f95c0e8d27be5d45`
- URL: https://github.com/jesusgavancho/CTFlagger/blob/b48911a9dd775bfd8c70d651f95c0e8d27be5d45/app/modules/doc_pdfcrack.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

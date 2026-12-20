# System Prompt Chunks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10DD2611B8CDD260`
> Repository: I-am-p0wer/CTF-Writeups
> Original path: 0xV0IDCTF/System_Prompt_Chunks/README.md
> Source: https://github.com/I-am-p0wer/CTF-Writeups/blob/d57a6c7da6af93620fc81a6a5864ab8310906225/0xV0IDCTF/System_Prompt_Chunks/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 0 XV 0 IDCTF
**Difficulty:** 

## Description

The model exported a context window but shuffled segment indexes by accident

## Concept

The model exported a context window but shuffled segment indexes by accident

## Objective

Reproduce the documented solution for System Prompt Chunks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

python, strings

## Phases

### exploitation: Solution

payloadをindex順に並び替えてbase64 decodeする。 練習を兼ねてPythonで書く。

```bash
localhost:~# strings context_chunks.json
  "model": "context-window-exporter-v1",
  "windowing_mode": "overwrite",
  "note": "chunk_index is the original context slot",
  "chunks": [
    {
      "segment_index": 2,
      "payload_b64": "X2J5Xw=="
    },
    {
      "segment_index": 0,
      "payload_b64": "MHhWb2lkew=="
    },
    {
      "segment_index": 3,
      "payload_b64": "Y29udGV4dH0="
    },
    {
      "segment_index": 1,
      "payload_b64": "c29ydGVk"
    }
```

### exploitation: Solution (command 2)

payloadをindex順に並び替えてbase64 decodeする。 練習を兼ねてPythonで書く。

```python
import base64

text = ["MHhWb2lkew==","c29ydGVk","X2J5Xw==","Y29udGV4dH0="]

plain = ""

for k in text:
	plain += base64.b64decode(k).decode()

print(plain)
```

## Source

- Repository: `I-am-p0wer/CTF-Writeups`
- Path: `0xV0IDCTF/System_Prompt_Chunks/README.md`
- Commit: `d57a6c7da6af93620fc81a6a5864ab8310906225`
- URL: https://github.com/I-am-p0wer/CTF-Writeups/blob/d57a6c7da6af93620fc81a6a5864ab8310906225/0xV0IDCTF/System_Prompt_Chunks/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

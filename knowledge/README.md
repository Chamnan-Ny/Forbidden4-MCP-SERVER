# Knowledge base

This directory is the server's reusable experience.

```text
knowledge/
  playbooks/    structured, parameterized solution recipes (JSON)
  writeups/     prose machine/CTF notes (Markdown/TXT)
    web/
    misc/
    pwn/
    crypto/
    forensics/
    stego/
    reverse/
    osint/
    active-directory/
    prolabs/
    labs/
  reference/    command notes, guides, readmes, garbled PDFs (not indexed)
```

Write-ups may live directly in `writeups/` or in a category subfolder. The
indexer uses the subfolder name as the category. `active-directory`,
`prolabs`, and `labs` are extra write-up collections because those documents
span several of the eight Jeopardy categories. `reference/` is intentionally
excluded from the write-up index.

Index everything into the local search database:

```bash
.venv/bin/python scripts/ingest_knowledge.py
```

During planning, the server retrieves the most relevant playbooks and
write-up sections and adds them to the strategy.

## Playbook format

```json
{
  "id": "web-jwt-none",
  "name": "JWT alg=none to admin access",
  "category": "web",
  "description": "What this solves and when to use it.",
  "when": {
    "signals": ["jwt", "login", "admin"],
    "services": ["http"],
    "os": ""
  },
  "steps": [
    {
      "id": "decode",
      "phase": "enumerate",
      "title": "Decode the JWT",
      "action": "Decode the header and payload.",
      "command": "",
      "code": "",
      "language": "python",
      "tool": "run_solver",
      "precondition": "",
      "expected": "header contains alg",
      "fallback": "inspect cookies and local storage",
      "risk": "low"
    }
  ],
  "tools": ["run_solver", "browser_automation"],
  "success_count": 0,
  "failure_count": 0
}
```

- `command` is a shell command template.
- `code` is a Python/bash/browser script template.
- `tool` can be `run_solver`, `browser_automation`, or empty.
- `{target}`, `{binary}`, `{username}`, etc. are filled at execution time.
- Do not store real flags in playbooks.

## PDF write-ups

PDFs are not indexed directly. Convert them to Markdown first:

```bash
.venv/bin/python scripts/import_pdf_writeup.py my-writeup.pdf --category web
```

The script extracts text with `pdftotext -layout`, writes
`knowledge/writeups/<category>/<name>.md`, and indexes it.

If the PDF is scanned/image-only, OCR it first:

```bash
ocrmypdf --skip-text my-writeup.pdf my-writeup-ocr.pdf
.venv/bin/python scripts/import_pdf_writeup.py my-writeup-ocr.pdf --category web
```

## Write-up format

Use Markdown headings. Each section becomes a separate retrieval chunk.

```markdown
# Machine name

## Recon
...

## Foothold
...

## Privilege escalation
...
```

## Safety

Playbook steps are templates, not blind commands. `run_playbook_step`
renders variables and refuses execution until `confirm=true` is passed.
Only use these notes on authorized CTF/lab targets.

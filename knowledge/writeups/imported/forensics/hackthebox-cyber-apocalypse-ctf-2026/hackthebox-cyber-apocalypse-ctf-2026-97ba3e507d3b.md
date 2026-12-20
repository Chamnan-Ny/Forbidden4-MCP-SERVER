# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D00786F2FD561602`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: forensics/Force Push/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/forensics/Force%20Push/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Force Push 17th June 2026 Prepared By: pacho Challenge Author(s): pacho Difficulty: Very Easy Category: Forensics

## Concept

Force Push 17th June 2026 Prepared By: pacho Challenge Author(s): pacho Difficulty: Very Easy Category: Forensics

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Comfortable with basic git (log, show, cat-file, fsck)
- Understanding that git is content-addressed and rewriting history does not immediately delete objects

## Tools

python, file, git

## Phases

### analysis: Analysing the repository

The challenge gives the full crownspire-deploy repo, including its .git directory. It is a plausible little Python project: a crownspire package (manifest model, HMAC signing, config, an S3-compatible reliquary client, a CLI), a tests/ suite, pyproject.toml, a Makefile, tox.ini, two GitHub Actions workflows, docs under docs/, example manifests, and a .env.example. Three contributors (Kestra Vayne, Doran Ash, Bram Toll) show up across ~36 commits over two and a half weeks - feature work, tests, d

```bash
git log --oneline --all
7ae3842 (HEAD -> main) docs: creds come from CI secret store / local .env only
4c92bf1 chore: gitignore .env and *.creds so keys never land in git again
7440b30 deploy.sh: load creds from env, retry once on 403
dbe130d bump version to 0.3.0-dev; update changelog
8ed496f chore: add bug report issue template
2b258f6 add key rotation script + ashmarch example manifest
1178aec docs: architecture overview
0a12d7d docs: security policy + CODEOWNERS
721969d cli: load local .env automatically (--env-file)
2944d91 tests: dotenv loader
5156ee7 add tiny built-in dotenv loader (no third-party dep)
3598356 cli: add altar subcommand
0c08713 tests: altar verification
694e71a add altar-side verification of published sets
5853566 release: 0.2.0
9933ea8 docs: deploy flow; add example manifests + helper scripts
c1cf223 ci: publish signed manifests on tag
281965b fix: deploy.sh used RELIQUARY_URL, should be RELIQUARY_ENDPOINT
e425f46 ci: lint + test matrix
4ed4526 chore: add .editorconfig and .gitattributes
efd2ad4 tests: utils helpers
81cd88b add utils: file walk, sha256, key split
9ebd640 add logging helper
6091838 docs: sigil manifest format
e3ef995 add changelog
fa59b17 packaging: pyproject + console entry point
e045e7c add Makefile
2362884 deploy.sh: sync signed manifests to reliquary
0958c03 tests: config, cli, reliquary client
073dfb3 wire up crownspire CLI (validate/sign/verify/publish)
9c1d10a add reliquary client over the aws cli
568b2e7 load config from environment
85eb265 tests: manifest model + signing
de0a9c4 add HMAC signing for manifests
700ea94 add manifest model with validation
f8361d3 initial reliquary deployer skeleton
```

**Expected:** show up across ~36 commits over two and a half weeks - feature work, tests, docs, a couple of releases, even a real bug fix - it reads like real work, which is the point: the clean history is meant to be convincing.

### analysis: Analysing the repository (command 2)

The challenge gives the full crownspire-deploy repo, including its .git directory. It is a plausible little Python project: a crownspire package (manifest model, HMAC signing, config, an S3-compatible reliquary client, a CLI), a tests/ suite, pyproject.toml, a Makefile, tox.ini, two GitHub Actions workflows, docs under docs/, example manifests, and a .env.example. Three contributors (Kestra Vayne, Doran Ash, Bram Toll) show up across ~36 commits over two and a half weeks - feature work, tests, d

```bash
git reflog
```

**Expected:** show up across ~36 commits over two and a half weeks - feature work, tests, docs, a couple of releases, even a real bug fix - it reads like real work, which is the point: the clean history is meant to be convincing.

### analysis: Alternative: inflate loose objects

Every loose object is just zlib(b" \0" + payload). Walk .git/objects/, inflate each, and grep:

```python
import os, zlib, re
objdir = "crownspire-deploy/.git/objects"
for sub in os.listdir(objdir):
    d = os.path.join(objdir, sub)
    if len(sub) != 2 or not os.path.isdir(d):
        continue
    for name in os.listdir(d):
        raw = zlib.decompress(open(os.path.join(d, name), "rb").read())
        payload = raw[raw.find(b"\0") + 1:]
        m = re.search(rb"HTB\{[^}]+\}", payload)
        if m:
            print(sub + name, m.group(0).decode())
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `forensics/Force Push/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/forensics/Force%20Push/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

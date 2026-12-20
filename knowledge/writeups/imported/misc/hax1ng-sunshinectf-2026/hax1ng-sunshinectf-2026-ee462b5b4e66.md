# VecNet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7CE782D47ABDC661`
> Repository: hax1ng/SunshineCTF-2026
> Original path: misc/vecnet/README.md
> Source: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/misc/vecnet/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

VecNet makes use of AI embedding technologies to speed up your database needs. Get started today! https://vec.web.2026.sunshinectf.games/

## Concept

Reproduce the documented solution for VecNet and recover the flag.

## Objective

Reproduce the documented solution for VecNet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- 1. Dump the exposed Git history
- 4. Invert the embedding (the AI part)
- 5. Crack the archive password
- Flag

## Tools

python, hashcat, git

## Phases

### exfiltration: 1. Dump the exposed Git history

dump_git.py reads /.git/HEAD, follows the ref to a commit, then recursively walks every commit → tree → blob object, decompressing each with zlib: This recovered five commits. A historical config.php (commit c3cd120) disclosed the MailHog basic-auth credentials, and a historical fetch.php revealed a server-side fetch route whitelisted to exactly one URL: http://localhost/files/specs.7z.

```python
BASE = "https://vec.web.2026.sunshinectf.games/.git/"
head = get("HEAD")                      # ref: refs/heads/master
sha  = get(ref).decode().strip()        # tip commit
fetch(sha)                              # recurse tree/parent objects
```

**Expected:** revealed a server-side fetch route whitelisted to exactly one URL: http://localhost/files/specs.

### analysis: 4. Invert the embedding (the AI part)

vec2text can approximately reverse a sentence embedding back to text. invert.py loads the GTR-base corrector and inverts the leaked vector with the exact parameters the mail disclosed (this is GPU work — it was offloaded to a GPU host): Reconstructed text: The user's first and last initials, three special characters followed by the magic string.*

```python
corrector = vec2text.load_pretrained_corrector("gtr-base")
result = vec2text.invert_embeddings(
    embeddings=embedding,          # the 768-d vector from collection.json
    corrector=corrector,
    num_steps=4,
    sequence_beam_width=5,
)
```

### analysis: 5. Crack the archive password

The recovered rule + the known SHA-256 define a tiny search space: sunshinectf8_. GPU hashcat found the exact preimage almost instantly: That password decrypts specs.7z:

```bash
7z x specs.7z -p'GR$*#sunshinectf8_'
cat flag.txt
```

**Expected:** GR$*#sunshinectf8_

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- A leaked .git directory is a full-source disclosure; always try /.git/HEAD.
- Old secrets and whitelisted internal routes live in git history, not just HEAD.
- Embeddings are not one-way. vec2text can recover the text behind a sentence
- Chain discipline: creds → proxy → vector store → embedding inversion → hash crack.

## Source

- Repository: `hax1ng/SunshineCTF-2026`
- Path: `misc/vecnet/README.md`
- Commit: `f0ff67fee71c2224b2bd50ceef0e3c3a62e20620`
- URL: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/misc/vecnet/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

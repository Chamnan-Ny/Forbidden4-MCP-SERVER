# Knowledge ingestion

This document describes the public write-up ingestion pipeline added to
`ctf-hunter-mcp`. The implementation is in `src/ctf_hunter_mcp/ingestion.py`;
storage is the existing playbook/RAG layer in `src/ctf_hunter_mcp/playbooks.py`.

## Design

```text
GitHub checkout / URL
        │
        ▼
Markdown parser (untrusted data)
        │  headings, fenced blocks, tables, badges, front matter
        ▼
Category + platform + step extraction
        │  challenge write-up OR handbook H2 section
        ▼
Sanitisation + static parse check + schema validation + quality gates
        │  flags, credentials, private keys, target IPs redacted
        │  Python compile / bash -n only; no execution
        ▼
Existing PlaybookStore
        ├── knowledge/playbooks/imported/<id>.json
        ├── knowledge/writeups/imported/<category>/<repo>/<id>.md
        └── SQLite knowledge.db
              ├── documents (FTS5)
              └── outcomes
```

No second database and no parallel retrieval path were introduced. The
importer feeds the existing `documents`/`outcomes` tables and the existing
`retrieve_for_challenge()` RAG call. `metadata_json` carries the richer public
schema, so the SQLite schema did **not** need to change.

## Schema mapping

The public eight-category schema is accepted directly:

| Public category | Retrieval category |
| --- | --- |
| `crypto` | `crypto` |
| `forensics` | `forensics` |
| `steganography` | `stego` |
| `web_exploitation` | `web` |
| `reverse_engineering` | `reverse` |
| `binary_exploitation` | `pwn` |
| `osint` | `osint` |
| `miscellaneous` | `misc` |

`phases` are converted into the existing `steps` format:

| Public field | Stored field |
| --- | --- |
| `phase` | `steps[].phase` (lowercase snake_case) |
| `action` | `steps[].action` |
| `command` | `steps[].command` |
| `purpose` | `steps[].purpose` and action fallback |
| `precondition` | `steps[].precondition` (documented requirements/installs) |
| `expect` / `expected` | `steps[].expected` |
| `next_step` | `steps[].next_step` |
| `fallback` | `steps[].fallback` |

`source.repository`, `source.url`, `source.author`, `source.license`,
`source.path`, `source.commit`, `source.original_url`, and
`verification.status`/`tested`/`notes`/`evidence` are preserved in the stored
JSON and included in the FTS body. Actual flags never enter the index.

Imported records also expose the public technique metadata:

- `technique_id` — permanent `TECH-XXXXXXXXXXXXXXXX` identifier;
- `prerequisites` — documented requirements/install commands;
- `phases` — mirror of the internal `steps` list;
- `source_urls`, `source_repository`, `author`, `license`;
- `concept` — underlying vulnerability or idea;
- `validation_status` / `validation_notes` — `unverified`,
  `partially_verified`, or `verified`, plus limitations;
- `pending_review` — new material queued against a `verified` record.

A `technique_index` SQLite table stores the identity, fingerprint, concept
signature, provenance, and validation status for fast exact and near-duplicate
lookups.

## Extraction rules

Challenge mode (`writeup`):

- one Markdown file becomes one playbook;
- H2/H3 sections with fenced code become phases;
- shell/GDB blocks become `command`; Python/Ruby/JS/PHP blocks become `code`;
  output blocks become `expected`; XML/HTML/SQL/HTTP payloads are retained as
  documented artifacts in the action text instead of being executed;
- headings are mapped to `recon`, `enumeration`, `analysis`, `exploitation`,
  `privilege_escalation`, `lateral_movement`, `exfiltration`,
  `flag_recovery`, or `post_exploitation`;
- metadata sections such as Room Info, Description, Concept Glossary, and
  Table of Contents do not become steps;
- only commands present in the source are emitted. No command is invented;
- documented prerequisites, requirement headings, and install commands are
  copied to the first step's `precondition`; absent documentation stays empty.

Technique mode (`technique`):

- used for handbook repositories such as `ljagiello/ctf-skills`;
- each H2 section with a code block and at least 100 characters of prose
  becomes one technique playbook;
- an `analysis` phase captures the documented pattern, followed by the
  implementation phase(s);
- “When it fails” / troubleshooting text becomes the fallback/lessons field;
- this keeps one documented technique per record instead of merging dozens of
  unrelated attacks into one playbook.

## Playbooks and companion write-ups

Each imported playbook is stored twice, deliberately:

- `knowledge/playbooks/imported/<id>.json` — structured, executable phases;
- `knowledge/writeups/imported/<category>/<repo>/<id>.md` — a derived
  Markdown write-up with the same phases, source URL, license, and lessons.

The companion document is generated from the playbook, not copied from the
original article. It gives the RAG index a prose view and makes the
`knowledge/writeups/` tree useful alongside `knowledge/playbooks/`. Both are
indexed in the same SQLite FTS5 database. The source URL and repository path
remain the authoritative attribution.

`scripts/export_imported_writeups.py` backfills or refreshes these companion
files:

```bash
.venv/bin/python scripts/export_imported_writeups.py --sanitize
```

## Quality gates

A file is rejected when it is an index/link list, a template, a repository
README, a stub that only links to an external article, too short to describe a
technique, or contains no extractable steps. Commands are not required for
every playbook: a prose-only challenge write-up is allowed only when it has at
least two documented phases, and it is reported with a validation warning.

`validate_playbook` checks:

- required name and non-empty phases;
- lowercase snake_case category/subcategory/phase names;
- provenance (`source.repository` or `source.url`);
- no `REPLACE_WITH` placeholders;
- no unredacted flags, private keys, or API tokens (checked per string, so flag
  halves listed in separate fields are not falsely joined);
- `verification.status=verified` only with `tested=true` and evidence/notes.

Snippets also get a static parse check before storage: Python via `compile()`,
shell via `bash -n`. Counts and short failure details are stored under
`source.static_validation`. This catches malformed or truncated snippets without
executing repository content. A parse pass is not a functional test.

## Sanitisation

Before storage, the importer:

- redacts flag-shaped values (`HTB{...}`, `UTFLAG{...}`, `flag{...}`, ...);
- redacts private-key blocks, cloud/API tokens, and `password=`-style values;
- replaces target IPv4 addresses with `{target_ip}` (loopback is preserved);
- strips screenshots, HTML, and image markup;
- keeps the original repository URL and commit so the source can be audited.

The importer never executes repository code. `run_playbook_step(confirm=true)`
is still the only execution path, and it runs through the existing Docker
solver/browser sandbox.

## Verification statuses

- `imported` — extracted from a public source, not independently run;
- `unverified` — imported but not yet reviewed;
- `tested` — independently executed, outcome recorded;
- `verified` — independently reproduced and evidence recorded;
- `failed` — reproduction failed;
- `needs_review` — provenance or technical quality needs a human check.

The default for batch imports is `imported`. A successful
`record_execution`/`record_playbook_outcome` updates success counts but does
**not** automatically mark a playbook verified.

## Tools

| Tool | Purpose |
| --- | --- |
| `validate_playbook` | Validate the public schema without saving. |
| `ingest_github_repository` | Local checkout or shallow GitHub clone; bounded, resumable, deduplicated, optional `refresh`. |
| `ingest_github_account` | Discover and ingest an account's CTF/write-up repositories. |
| `github_ingestion_status` | Reports, checkpoint statuses, tracked files, and recent errors. |
| `search_knowledge` | Unified playbook/write-up search plus counts. |
| `retrieve_playbooks` | Full playbooks with phases for a challenge description. |
| `list_knowledge` | Documents and counts by kind/category/status. |
| `record_execution` | Deprecated alias for `record_playbook_outcome`. |
| `update_verification_status` | Guarded status changes. |

Existing tools remain available: `index_knowledge`, `ingest_playbook`,
`ingest_writeup`, `list_playbooks`, `search_playbooks`, `get_playbook`,
`run_playbook_step`, and `record_playbook_outcome`.

### Write-up registry, auto-category, and ingest jobs

`writeup_registry` records canonical URL, body content hash, title key,
category, source path, doc prefix, chunk count, event id, and job id. Both
`ingest_writeup` and `ingest_writeup_batch` consult it before indexing:
duplicate URLs or hashes are skipped (`duplicate_url` / `duplicate_hash`),
while re-ingesting the same source updates it in place. Front matter keys
`url`, `category`, and `event_id` are honoured; `category="auto"` runs the
shared keyword classifier (explicit category > front matter > parent category
folder > classifier). The classifier uses the high-signal
`classifier.score_writeup_text` keyword subset (threshold 10, 1.5x margin) so
generic mentions of http/github/image stay `misc`; the curated benchmark lives
in `tests/fixtures/writeup_category_bench.json`. `lookup_writeup`,
`writeup_registry_stats`, `rebuild_writeup_registry`, and
`prune_writeup_duplicates` inspect, backfill, or prune the registry. Backfill
runs once automatically when the registry is empty but write-up docs exist
(`CTF_HUNTER_AUTO_REGISTRY_BACKFILL=0` disables it); pruning is a dry run by
default and deletes duplicate documents/FTS rows only with
`dry_run=false, confirm=true`, keeping the canonical source and marking
registry rows with `duplicate_of`.

The hybrid auto-category classifier combines the keyword layer with
`writeup_category_model.json` (TF-IDF unigrams + logistic regression, trained
offline by `scripts/train_writeup_classifier.py`; stdlib-only inference).
`scripts/benchmark_retrieval_quality.py` measures recall@5/MRR/top-1/index
size/latency before and after pruning. Backups are managed by
`scripts/manage_knowledge_backups.py` (keep newest 2 + last 14 days, zstd,
dry-run unless `--apply`).

Long-running ingestion records `ingest_jobs` rows: `tool`, `kind`, `owner`
(`user@host:pid/thread`), parameters, counters, progress JSON, and timestamps.
`list_ingest_jobs(active_only=true)` / `get_ingest_job(job_id)` show live
progress and flag a running job as stale after two hours without a heartbeat;
`get_ingestion_status` embeds registry stats and active/recent jobs.

## Running a batch

```bash
# One repository, all quality candidates:
.venv/bin/python scripts/ingest_github_writeups.py \
  --repo /path/to/checkout --limit 0

# Only a subdirectory:
.venv/bin/python scripts/ingest_github_writeups.py \
  --repo /path/to/checkout --include '02-web/writeups/**' --limit 20

# Technique handbook:
.venv/bin/python scripts/ingest_github_writeups.py \
  --repo /path/to/ctf-skills --mode technique --limit 100

# Account discovery plus upstream refresh:
.venv/bin/python scripts/ingest_github_writeups.py \
  --account hax1ng --max-repos 20 --limit-per-repo 5 --refresh

# Preview only:
.venv/bin/python scripts/ingest_github_writeups.py \
  --repo /path/to/checkout --limit 10 --dry-run
```

Checkpoints are written to
`<data_dir>/ingestion/checkpoints/<owner>-<repo>.json`, where `data_dir`
defaults to `~/.local/share/ctf-hunter-mcp`. A repeated run skips unchanged
files and only updates changed sources. `--refresh` fetches the latest commit
first; `--reset` ignores the checkpoint for that run but still deduplicates
against stored playbooks.

## Imported corpus (snapshot 2026-11-25)

| Repository | Imported | Type | License |
| --- | ---: | --- | --- |
| `ljagiello/ctf-skills` | 570 | technique sections | MIT |
| `apoirrier/CTFs-writeups` | 153 | challenges | not stated in repo |
| `ByteBandits/writeups` | 74 | challenges | not stated in repo |
| `Hope0351/CTF-collection` | 54 | PwnLand techniques + mirrored articles | MIT repository |
| `Aymwvn/CTF-Writeups` | 22 | challenges | not stated in repo |
| `r3b0rnsh4d0ws/ctf-archive` | 30 | challenges | not stated in repo |
| `CUCTF/ctf-writeups` | 20 | challenges | not stated in repo |
| `kossiitkgp/ctf-writeups` | 17 | challenges | not stated in repo |
| `JoeLipinski/CTF-Writeups` | 15 | challenges | MIT |
| `RazEini/ctf-writeups` | 4 | challenges | MIT |
| `Serotav/Writeups` | 3 | V8 exploitation research | not stated in repo |
| `umair-aziz025/CTF_WRITEUPS` | 35 | challenges, notebooks, scripts | not stated in repo |
| `patorsiang/ctf-writeups` | 25 | challenges + 2 notebooks | not stated in repo |
| `sameerfakhoury/CTFWriteups` | 5 | OSINT/misc challenges | not stated in repo |
| `USTC-Hackergame/hackergame2021-writeups` | 20 | player writeups | MIT |
| `RPISEC/HackTheVote` | 9 | challenge writeups | custom/see LICENSE |
| `Nu1LCTF/n1ctf-2018` | 2 | challenge writeups | custom/see LICENSE |
| `LCTF/LCTF2017` | 7 | challenge writeups | not stated in repo |
| `LCTF/LCTF2018` | 10 | challenge writeups | custom/see LICENSE |
| `ByamB4/Common-CTF-Challenges` | 10 | technique handbooks | not stated in repo |
| `project-sekai-ctf/sekaictf-2023` | 8 | challenge solutions | custom/see LICENSE |
| `project-sekai-ctf/sekaictf-2024` | 6 | challenge solutions | custom/see LICENSE |
| `project-sekai-ctf/sekaictf-2025` | 2 | challenge solutions | custom/see LICENSE |
| `downunderctf/Challenges_2025_Public` | 16 | challenge writeups | custom/see LICENSE |
| `HeroCTF/HeroCTF_v5` | 20 | challenge writeups | custom/see LICENSE |
| `fuzzland/blazctf-2023` | 4 | blockchain challenges | custom/see LICENSE |
| `hax1ng/*` (20 repos) | 137 | challenges | per-repo, mostly MIT |
| `AnouarVision/ctf-writeups` | 20 | challenges | not stated in repo |
| `ZebaLive/ctf-writeups` | 20 | challenges | MIT |
| `amyy45/CTF-Writeups` | 20 | challenges | not stated in repo |
| `silly-lily/CTF-Writeups` | 29 | challenges | not stated in repo |
| `DHRUV-MULANI/zero-trace-ctf-writeups` | 19 | challenges | MIT |
| `momenbasel/htb-writeups` | 21 | HTB machine writeups | MIT |
| `migueltc13/TryHackMe` | 8 | THM walkthroughs | custom/see LICENSE |
| `jon-brandy/hackthebox` | 15 | HTB writeups | custom/see LICENSE |
| `vivian-dai/PicoCTF2021-Writeup` | 15 | picoCTF writeups | custom/see LICENSE |
| `Cajac/picoCTF-Writeups` | 17 | picoCTF writeups | not stated in repo |
| `PlatyPew/picoctf-2018-writeup` | 15 | picoCTF writeups | not stated in repo |
| `Esther7171/TryHackMe-Walkthroughs` | 13 | THM walkthroughs | custom/see LICENSE |
| `darth-web/HackTheBox` | 15 | HTB machine writeups | not stated in repo |
| `GohEeEn/TryHackMe-Write-Up` | 8 | THM writeups | custom/see LICENSE |
| `HHousen/PicoCTF-2021` | 15 | picoCTF writeups | not stated in repo |
| `noamgariani11/picoCTF-2024-Writeup` | 5 | picoCTF writeups | not stated in repo |
| `frankwxu/digital-forensics-lab` | 21 | forensics labs/notebooks | custom/see LICENSE |
| `Dvd848/CTFs` | 25 | recent CTF writeups | not stated in repo |
| `wnagzihxa1n/CTF-Mobile-Tutorial` | 20 | mobile CTF tutorials | not stated in repo |
| `DERE-ad2001/Frida-Labs` | 15 | Frida instrumentation labs | custom/see LICENSE |
| `gabimarti/crackmes-solutions` | 15 | crackme reversing writeups | not stated in repo |
| `david942j/ctf-writeups` | 4 | pwn/CTF writeups | not stated in repo |
| `r3kapig/writeup` | 15 | CTF writeups | not stated in repo |
| `justcatthefish/ctf-writeups` | 20 | CTF writeups | per-challenge licenses |
| `mzet-/ctf-writeups` | 14 | CTF/vulnerability labs | not stated in repo |
| `ashutosh1206/Crypton` | 13 | crypto handbook sections | custom/see LICENSE |
| `Orelbenr/cryptopals-writeups` | 8 | cryptopals sets | custom/see LICENSE |
| `pcw109550/write-up` | 15 | recent CTF writeups | custom/see LICENSE |
| `maple3142/My-CTF-Challenges` | 45 | challenge solutions | not stated in repo |
| `balsn/ctf_writeup` | 20 | CTF writeups | not stated in repo |
| `ProbiusOfficial/PHPSerialize-labs` | 1 | PHP unserialize lab | custom/see LICENSE |
| `shimmeris/CTF-Web-Challenges` | 12 | web challenge writeups | not stated in repo |
| `imagemlt/CTF_web_dockers` | 5 | web challenge notes | not stated in repo |
| `swisskyrepo/PayloadsAllTheThings` | 60 | payload/exploitation handbook | custom/see LICENSE |
| `Cryptogenic/Exploit-Writeups` | 15 | exploit writeups | custom/see LICENSE |
| `guyinatuxedo/nightmare` | 50 | pwn/reversing notes | not stated in repo |
| `mito753/Kernel-Exploit-Dojo` | 50 | kernel exploitation writeups | not stated in repo |
| `ir0nstone/cybersec-notes` | 50 | pwn/web/rev notes | custom/see LICENSE |
| `shellphish/how2heap` | 24 | heap exploitation demos | custom/see LICENSE |
| `Crypto-Cat/CTF` | 3 | CTF writeups | not stated in repo |
| `bash-c/pwn_repo` | 3 | pwn writeups | not stated in repo |
| `Naetw/CTF-pwn-tips` | 1 | pwn cheatsheet | not stated in repo |
| `HackTricks-wiki/hacktricks` | 30 | pentest/CTF handbook | custom/see LICENSE |
| `ctf-wiki/ctf-wiki` | 25 | CTF wiki | custom/see LICENSE |
| `firmianay/CTF-All-In-One` | 20 | CTF handbook | custom/see LICENSE |
| `ProbiusOfficial/Hello-CTF` | 20 | CTF handbook | custom/see LICENSE |
| `0xsyr0/Awesome-Cybersecurity-Handbooks` | 15 | security handbooks | custom/see LICENSE |
| `swisskyrepo/InternalAllTheThings` | 25 | AD/internal pentest handbook | not stated in repo |
| `w181496/Web-CTF-Cheatsheet` | 1 | web CTF cheatsheet | not stated in repo |

| `Gems52/deadface-ctf-2026-writeups` | 18 | challenges | MIT |
| `V3innn/ctf-writeups` | 6 | challenges | not stated in repo |
| Curated/local playbooks | 11 | challenges | project MIT |

Category totals for playbooks: misc 749, crypto 485, pwn 355, web 326,
forensics 223, reverse 220, stego 53, OSINT 49; 7 records use a legacy category alias.

The imported playbooks have companion Markdown files under
`knowledge/writeups/imported/`. The index currently holds 2,467 playbooks and
39,804 write-up sections (42,271 documents total), including the pre-existing
OSCP/lab notes. 132 playbooks had explicitly documented prerequisites; nine
preserve explicit failed approaches. 902 of 4,704 static snippet checks failed
and are recorded as unverified; none were executed.

## Licensing and attribution

Every imported record stores the repository, file path, commit, license field,
and (when available) the original article URL. The importer derives
methodology and short commands; it does not copy the article body into the
playbook.

- MIT/CC0 repositories are used under their stated terms.
- Repositories without a license file are marked `not stated` and carry a
  `usage_note`; review before redistributing the derived JSON.
- `Hope0351/CTF-collection` mirrors third-party articles. Only content-bearing,
  CTF-specific files were selected; `20-events/*/writeups` link stubs and
  index pages were skipped. The original article URL is retained when the
  mirror header provides it.

## Known limitations

- `GoPWNIt-CTF-Writeup` is not available: GitHub returns 404 for the listed
  URL and the `GoPWNIt/CTF-Writeup` alternative.
- `ExploringSecurity/CTF-Resources` is a small link index (one crypto resource
  file), not a write-up collection; nothing met the quality gates.
- `Hope0351/CTF-collection` is a 1.3 GB archive. A blobless sparse checkout was
  used; 4,836 Markdown files were present, but 3,245 event files are link stubs
  and most category files are mirrored third-party articles. The import is
  intentionally bounded.
- Automatic extraction cannot judge exploit correctness. Imported records stay
  `imported` until independently reproduced in the lab.
- Static parse checks catch malformed snippets only. A passing snippet may still
  need challenge-specific paths, credentials, or network access; a failing
  partial snippet is not proof that the technique is wrong.

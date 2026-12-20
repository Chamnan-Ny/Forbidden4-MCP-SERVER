# GitHub write-up ingestion

The importer turns public CTF write-ups and technique handbooks into local
playbooks for RAG. It is incremental, provenance-preserving, and conservative:
it stores methodology and commands, never live flags, credentials, or private
keys.

## PDF and HTML documents

Repositories can now contribute `.pdf`, `.html`, and `.htm` files in addition
to Markdown and notebooks. A document is extracted to normalized Markdown,
then passed through the same validation, deduplication, conflict-review, and
FTS pipeline. The checkpoint stores the original SHA-256 and format, so
unchanged documents are skipped on later syncs.

Use `include_documents=false` to keep a repository Markdown-only, or an
`include` glob such as `**/*.pdf` to scope a batch. `max_document_mb` and
`max_document_pages` bound the work. `ocr=auto` is the default; scanned PDFs
without Tesseract are recorded as `ocr_required`.

For raw PDF/HTML URLs, add an `url` source or call `ingest_document`. For a
local directory, use `ingest_local_folder`. `reprocess_source` forces
re-extraction when the extractor or OCR setup improves. See
[DOCUMENT_INGESTION.md](DOCUMENT_INGESTION.md).

## Source set

The initial batch covers these sources:

| Source | Kind | Notes |
| --- | --- | --- |
| `hax1ng` | account | 20 recent CTF/write-up repositories discovered by the GitHub API |
| `AnouarVision/ctf-writeups` | repository | CryptoHack and challenge notes; license not stated |
| `ZebaLive/ctf-writeups` | repository | MIT |
| `DHRUV-MULANI/zero-trace-ctf-writeups` | repository | MIT |
| `V3innn/ctf-writeups` | repository | license not stated |
| `amyy45/CTF-Writeups` | repository | license not stated |
| `silly-lily/CTF-Writeups` | repository | license not stated |
| `Gems52/deadface-ctf-2026-writeups` | repository | MIT |

Repositories are shallow-cloned under
`~/.local/share/ctf-hunter-mcp/ingestion/repos/`. Their Markdown is parsed as
data; repository code is never run.

### Expanded source batch (2026-11-25)

| Source | License | Scoped import |
| --- | --- | --- |
| `Hope0351/CTF-collection` | MIT | `01-pwn/archives/PwnLand/**` (bounded; the full archive is 1.3 GB) |
| `kossiitkgp/ctf-writeups` | not stated | first 20 quality candidates |
| `CUCTF/ctf-writeups` | not stated | first 20 quality candidates |
| `RazEini/ctf-writeups` | MIT | all quality candidates |
| `Serotav/Writeups` | not stated | technique mode, forced `binary_exploitation` |
| `r3b0rnsh4d0ws/ctf-archive` | not stated | first 30 quality candidates |
| `JoeLipinski/CTF-Writeups` | MIT | first 10 quality candidates |
| `apoirrier/CTFs-writeups` | not stated | incremental; already fully imported |
| `Aymwvn/CTF-Writeups` | not stated | incremental; already fully imported |
| `umair-aziz025/CTF_WRITEUPS` | not stated | recent 2026 challenges; 35 quality candidates |
| `patorsiang/ctf-writeups` | not stated | 25 writeups plus 2 converted notebooks; large collection notebook skipped |
| `sameerfakhoury/CTFWriteups` | not stated | 5 actionable OSINT/misc writeups; prose-only stubs rejected |

### Official challenge repository batch (2026-11-25)

| Source | License | Scoped import |
| --- | --- | --- |
| `USTC-Hackergame/hackergame2021-writeups` | MIT | player writeups |
| `RPISEC/HackTheVote` | custom/see LICENSE | challenge writeups |
| `Nu1LCTF/n1ctf-2018` | custom/see LICENSE | solution-bearing writeups |
| `LCTF/LCTF2017` | not stated | solution-bearing writeups |
| `LCTF/LCTF2018` | custom/see LICENSE | solution-bearing writeups |
| `ByamB4/Common-CTF-Challenges` | not stated | category technique handbooks |
| `project-sekai-ctf/sekaictf-2023` | custom/see LICENSE | `**/solution/**` |
| `project-sekai-ctf/sekaictf-2024` | custom/see LICENSE | `**/solution/**` |
| `project-sekai-ctf/sekaictf-2025` | custom/see LICENSE | `**/solution/**` |
| `downunderctf/Challenges_2025_Public` | custom/see LICENSE | `**/solve/**` |
| `HeroCTF/HeroCTF_v5` | custom/see LICENSE | writeup sections |
| `fuzzland/blazctf-2023` | custom/see LICENSE | solution-bearing writeups |

No-solution challenge repositories are disabled after inspection:

- `project-sekai-ctf/sekaictf-2022` — challenge descriptions and artifacts only.
- `trailofbits/ctf-challenges` — challenge sources only.
- `trijaze/CTF_Note` — exact fork of `apoirrier/CTFs-writeups`.
- `gregootz/CTF_WRITEUP` — GitHub returns 404.

### Platform-walkthrough batch (2026-11-26)

Imported with per-source limits:

| Source | Scope | License |
| --- | --- | --- |
| `migueltc13/TryHackMe` | `write-ups/**` | custom/see LICENSE |
| `momenbasel/htb-writeups` | HTB machines | MIT |
| `jon-brandy/hackthebox` | HTB challenges | custom/see LICENSE |
| `vivian-dai/PicoCTF2021-Writeup` | picoCTF 2021 | custom/see LICENSE |
| `Cajac/picoCTF-Writeups` | picoCTF archive | not stated |
| `PlatyPew/picoctf-2018-writeup` | picoCTF 2018 | not stated |
| `Esther7171/TryHackMe-Walkthroughs` | THM walkthroughs | custom/see LICENSE |
| `darth-web/HackTheBox` | HTB machines | not stated |
| `GohEeEn/TryHackMe-Write-Up` | THM rooms | custom/see LICENSE |
| `HHousen/PicoCTF-2021` | picoCTF 2021 | not stated |
| `noamgariani11/picoCTF-2024-Writeup` | picoCTF 2024 | not stated |

Disabled after inspection:

- `Hackplayers/hackthebox-writeups` — 728 PDF writeups. PDF ingestion is now
  supported, but this checkout uses sparse checkout and does not contain the
  PDFs. Re-enable only after confirming the PDFs are present and using a small
  `limit`.
- `edoardottt/tryhackme-ctf` — answer keys without reusable methodology.
- `Ignitetechnologies/Vulnhub-CTF-Writeups` — README and image only.

Skipped after inspection:

- `trijaze/CTF_Note` — exact fork of `apoirrier/CTFs-writeups` at the same HEAD.
- `0xnull-sec/ctf-writeups` — README/template only, no writeups.
- `gregootz/CTF_WRITEUP` — GitHub returns 404.

### Forensics and tooling batch (2026-11-26)

| Source | Scope | Result |
| --- | --- | --- |
| `frankwxu/digital-forensics-lab` | notebooks and lab writeups | 17 new, 3 merged |
| `Dvd848/CTFs` | recent `202[3-6]_*` | 25 new |

Disabled after inspection:

- `DominicBreuker/stego-toolkit` — tooling/screening scripts, no challenge writeups.
- `Tokeii0/LovelyMem` — desktop-tool and developer documentation.
- `evyatarmeged/stegextract` — README-only utility.
- `stuxnet999/MemLabs` — challenge descriptions only, no solutions.

### Reversing and mobile batch (2026-11-26)

| Source | Scope | License |
| --- | --- | --- |
| `wnagzihxa1n/CTF-Mobile-Tutorial` | mobile CTF tutorials | not stated |
| `DERE-ad2001/Frida-Labs` | Frida labs | custom/see LICENSE |
| `gabimarti/crackmes-solutions` | crackme writeups | not stated |
| `david942j/ctf-writeups` | solution-bearing writeups | not stated |
| `r3kapig/writeup` | CTF writeups | not stated |
| `justcatthefish/ctf-writeups` | CTF writeups | per-challenge licenses |
| `mzet-/ctf-writeups` | old CTF/vulnerability labs | not stated |

Disabled after inspection:

- `N4NU/Reversing-Challenges-List` — link/index repository without solutions.
- `PELock/CrackMeZ3S-CTF-CrackMe-Tutorial` — root README plus C++ source only.

### Crypto and recent CTF batch (2026-11-26)

| Source | Scope | License |
| --- | --- | --- |
| `ashutosh1206/Crypton` | technique-mode crypto handbook sections | custom/see LICENSE |
| `Orelbenr/cryptopals-writeups` | cryptopals sets, forced `crypto` | custom/see LICENSE |
| `pcw109550/write-up` | recent `202[2-3]/**` writeups | custom/see LICENSE |
| `maple3142/My-CTF-Challenges` | challenge solutions | not stated |
| `balsn/ctf_writeup` | CTF writeups | not stated |

Disabled after inspection:

- `ANSSI-FR/cry-me` — cryptographic messaging application/deployment documentation, not CTF writeups.

### Web payload and challenge batch (2026-11-26)

| Source | Scope | License |
| --- | --- | --- |
| `maple3142/My-CTF-Challenges` | incremental challenge solutions | not stated |
| `ProbiusOfficial/PHPSerialize-labs` | PHP object-injection lab | custom/see LICENSE |
| `shimmeris/CTF-Web-Challenges` | web challenge writeups, forced `web_exploitation` | not stated |
| `imagemlt/CTF_web_dockers` | web challenge notes, forced `web_exploitation` | not stated |
| `swisskyrepo/PayloadsAllTheThings` | payload/exploitation handbook, bounded import | custom/see LICENSE |

Disabled after inspection:

- `orangetw/My-CTF-Web-Challenges` — challenge source with only a root README.
- `LandGrey/upload-labs-writeup` — root README and images only.
- `tsug0d/MyAwesomeWebChallenge` — source/scripts without Markdown methodology.
- `w181496/Web-CTF-Cheatsheet` — root README cheatsheet only.

### Exploit and pwn handbook batch (2026-11-26)

| Source | Scope | License |
| --- | --- | --- |
| `Cryptogenic/Exploit-Writeups` | exploit writeups | custom/see LICENSE |
| `guyinatuxedo/nightmare` | pwn/reversing notes | not stated |
| `mito753/Kernel-Exploit-Dojo` | kernel exploitation writeups | not stated |
| `ir0nstone/cybersec-notes` | pwn/web/reversing notes | custom/see LICENSE |
| `shellphish/how2heap` | documented C heap demos, opt-in script mode | custom/see LICENSE |
| `Crypto-Cat/CTF` | CTF writeups | not stated |
| `bash-c/pwn_repo` | pwn writeups | not stated |
| `Naetw/CTF-pwn-tips` | root README cheatsheet | not stated |
| `david942j/ctf-writeups` | incremental solution writeups | not stated |

Disabled after inspection:

- `alanvivona/pwnshop` — documentation without solution steps.
- `RPISEC/MBE` — course/lab sources and errata only.

### Large archive batch (2026-11-26)

Registered and ingested with per-source limits: `google/google-ctf`, the
`ctfs/write-ups-2014/2015/2016/2017` archives, `p4-team/ctf`,
`pwning/public-writeup`, `perfectblue/ctf-writeups`, `Adamkadaban/CTFs`,
`susers/Writeups`, `The-Viper-One/Pentest-Everything`, `bl4de/ctf`,
`Dest1ny-Sec/Des-CTF-Knowledge`, `testert1ng/hacker101-ctf`,
`l4wio/CTF-challenges-by-me`, `shiltemann/CTF-writeups-public`,
`thezakman/CTF-Heaven`, `yuawn/CTF`, `GTekSD/SUASS`,
`onealmond/hacking-lab`, `NeSE-Team/OurChallenges`,
`ByteBandits/writeups`, `w181496/CTF`, `qwaz/solved-hacking-problem`,
`peperunas/pasticciotto`, and `VoidHack/write-ups`.

The large historical archives were sampled with low per-run limits; later
syncs will continue from their file checkpoints. `ByteBandits/writeups` was
already fully represented in the database and produced no new records.

### Handbook and knowledge-base batch (2026-11-26)

New sources ingested with limits: `HackTricks-wiki/hacktricks`,
`ctf-wiki/ctf-wiki`, `firmianay/CTF-All-In-One`,
`ProbiusOfficial/Hello-CTF`, `0xsyr0/Awesome-Cybersecurity-Handbooks`, and
`swisskyrepo/InternalAllTheThings`.

Existing sources refreshed incrementally: `swisskyrepo/PayloadsAllTheThings`,
`shellphish/how2heap`, `guyinatuxedo/nightmare`,
`frankwxu/digital-forensics-lab`, `ljagiello/ctf-skills`,
`w181496/Web-CTF-Cheatsheet`, `Naetw/CTF-pwn-tips`,
`mito753/Kernel-Exploit-Dojo`, and `ir0nstone/cybersec-notes`.

Disabled after inspection:

- `Ignitetechnologies/Privilege-Escalation` — cheatsheet without actionable phases.
- `JohnHammond/ctf-katana` — tool repository with only a root README.
- `RPISEC/MBE` and `stuxnet999/MemLabs` — challenge descriptions/sources without solutions.

### Review and revision governance

Validated records keep their original phases when conflicting material arrives.
The incoming steps are stored under `pending_review` and can be handled with:

- `list_pending_reviews` — inspect queued conflicts;
- `resolve_pending_review` — acknowledge, dismiss, or apply the incoming steps;
- `list_playbook_versions` — inspect retained JSON revisions;
- `restore_playbook_version(confirm=true)` — restore a prior revision.

Revision snapshots live under
`~/.local/share/ctf-hunter-mcp/history/playbooks/<id>/` and are not indexed as
separate knowledge records.

### Configured source registry

`~/.local/share/ctf-hunter-mcp/ingestion/sources.json` stores repeatable sources with their
kind, category filter, mode, import limit, and last sync state. Add a source
once, then sync all enabled sources on demand or from a scheduled job:

```text
add_ingestion_source(value="owner/repo", limit=20)
sync_ingestion_sources(refresh=true)
github_ingestion_status()
```

`sync_ingestion_sources` uses a lock file, skips unchanged files through the
per-repository checkpoint, records the last commit/status/error count, and
writes `reports/github-sync-*.json`.

## Pipeline

1. **Discover** Markdown and Jupyter notebooks, skipping vendor/build
   directories, index pages, templates, and non-English language variants when
   an English/default file exists. Notebooks are converted from their markdown
   and code cells without execution; collection notebooks over 80 cells are
   skipped as low-signal.
2. **Classify** each file by category, subcategory, platform, tools, services,
   technologies, and operating system.
3. **Extract** phases from solution sections, fenced commands, code, expected
   output, documented prerequisites/install commands, failure advice, and
   flag-recovery method.
4. **Redact** flag-shaped strings, credentials, private keys, and
   challenge-specific IPv4 addresses before validation and storage.
5. **Parse-check** Python snippets with `compile()` and shell snippets with
   `bash -n`. This is static only; no downloaded code is executed.
6. **Validate** the public schema, category, phases, provenance, URL, and
   verification state.
7. **Deduplicate** by repository + path, technique fingerprint, and content
   hash for cross-file copies.
8. **Save** the playbook JSON and a companion Markdown write-up, then index both
   in SQLite FTS5.

Every record keeps:

- `source.repository`
- `source.path` and `source.url` (commit-pinned)
- `source.commit`
- `source.author`
- `source.license` (or `not stated`)
- `source.retrieved_at`
- `source.content_sha256`
- `source.playbook_sha256`
- `source.extractor_version`
- `source.static_validation`

Records start with `verification.status = "imported"` and
`tested = false`. A static parse pass does **not** make a technique verified.

## Incremental state

Checkpoints live under
`~/.local/share/ctf-hunter-mcp/ingestion/checkpoints/<repo>.json`. Each entry is
keyed by repository-relative path and stores the source SHA-256, import status,
and playbook id. Re-running an unchanged repository is cheap and does not
re-import files.

Use `refresh=true` tool argument or `--refresh` on the script to fetch the
latest commit first. Changed files are reprocessed; unchanged imported and
rejected/skipped files stay cached. A change to `INGESTION_VERSION` invalidates
the cache so earlier rejections are reviewed again. `reset=true` ignores the
checkpoint for one run but still deduplicates against stored playbooks.

## Deduplication

Three checks, in order:

1. **Same source**: repository + path, or exact source URL. A changed extractor
   version updates the record instead of duplicating it.
2. **Technique fingerprint**: a SHA-256 over name, category, subcategory, and
   normalized steps. Identical techniques from another path are skipped.
3. **Content hash**: exact copied files at different paths (for example
   `writeup.md` and `writeup-en.md`) are skipped.

Near-duplicates are also checked with a distinctive-term similarity score over
name, concept, description, tools, and commands. A conservative match is merged
into the existing record instead of creating a new one. Merged records keep the
existing `technique_id`, append all source URLs, union tools and indicators, and
add only missing phases. If the existing record is `verified`, new unverified
material is queued in `pending_review` and the validated phases are preserved.

## Technique record schema

Every playbook now carries both the internal retrieval fields and the public
technique metadata:

| Field | Meaning |
| --- | --- |
| `technique_id` | `TECH-` plus 16 hex characters, stable across updates/merges |
| `name`, `category`, `subcategory` | Technique identity and classification |
| `description`, `concept` | What the technique does and the underlying flaw |
| `prerequisites` | Documented tools, conditions, and install commands |
| `phases` / `steps` | The same ordered methodology; `steps` is the internal alias |
| `source_urls` | All original GitHub/writeup URLs, including merged sources |
| `source_repository`, `author`, `license` | Attribution and license |
| `validation_status` | `unverified`, `partially_verified`, or `verified` |
| `validation_notes` | Test results, limitations, and pending-review notes |
| `negative_results` | Explicitly documented failed approaches and dead ends |
| `created_at`, `updated_at` | Creation is preserved on every update |

Internal `verification.status` remains for compatibility: `imported` maps to
`unverified`, `tested` to `partially_verified`, and platform-backed `verified`
to `verified`. A static parse or sandbox smoke test never produces `verified`.

## Statistics and errors

- Aggregate report: `reports/github-ingest-*.json`
- Per-run account report:
  `reports/github-ingest-<account>-<timestamp>.json`
- Repository checkpoints: `~/.local/share/ctf-hunter-mcp/ingestion/checkpoints/`
- Shared ingestion error log (repository and account failures):
  `~/.local/share/ctf-hunter-mcp/ingestion/errors.jsonl`

The `github_ingestion_status` MCP tool summarizes the latest reports,
checkpoint statuses, tracked files, and recent errors.

Counters include `discovered`, `writeups_processed`, `candidates`,
`techniques_created`, `techniques_updated`, `imported`, `updated`, `merged`,
`near_duplicates`, `duplicates`, `unverified`, `cached`, `language_skipped`,
`rejected`, `validation_results`, `static_checked`, `static_passed`, and
`static_failed`. Per-file rejection details stay in the report JSON.

## Usage

```bash
# One repository or local checkout.
.venv/bin/python scripts/ingest_github_writeups.py \
  --repo https://github.com/Gems52/deadface-ctf-2026-writeups \
  --limit 20 --refresh

# An account's discovered CTF repositories.
.venv/bin/python scripts/ingest_github_writeups.py \
  --account hax1ng --max-repos 20 --limit-per-repo 5 \
  --max-repo-kb 10000 --refresh

# Dry run with a report.
.venv/bin/python scripts/ingest_github_writeups.py \
  --repo https://github.com/silly-lily/CTF-Writeups \
  --limit 10 --dry-run --report reports/silly-lily-preview.json
```

MCP equivalents: `ingest_github_repository`, `ingest_github_account`,
`add_ingestion_source`, `sync_ingestion_sources`, and
`github_ingestion_status`.

For a scheduled sync, run the source sync from cron or a systemd timer:

```cron
0 */6 * * * cd /root/ctf-hunter-mcp && .venv/bin/python scripts/ingest_github_writeups.py --sync-sources --refresh >> reports/github-sync.log 2>&1
```

The sync lock prevents overlapping cron runs. A stale lock older than six
hours is reclaimed automatically after an interrupted process.

## Validation policy

Static parsing catches malformed snippets and obvious truncation. It does not
prove a technique works. `sandbox_validate_playbook(confirm=true)` can run one
snippet in networkless Docker as a runtime smoke test; success is recorded as
`partially_verified`, never `verified`. Full dynamic validation is manual:

1. Choose a snippet that is safe and relevant.
2. Run it only inside the challenge-specific Docker sandbox with
   `network="none"` unless the authorized target requires otherwise.
3. Record the command, exit code, and observed output.
4. Update the playbook with `update_verification_status` and `tested=true`
   plus evidence before considering `verified`.

This keeps untrusted repository content from executing automatically.

## Automatic learning after a solve

When a flag is accepted by the platform, `verify_flag`/`submit_flag_ctfd` and
the autonomous engine call `learn_from_solve`. The learner:

- reads the challenge classification, run steps, and non-flag findings;
- creates or updates one technique record per successful built-in technique;
- uses a stable `TECH-...` ID derived from the built-in technique, so repeated
  solves update the same record instead of creating duplicates;
- records the challenge/run as provenance in `source.challenge_id`;
- never stores the flag or a candidate value;
- marks the record `partially_verified` because one solve is not a general
  reproduction;
- writes `reports/learning-<challenge>-*.json` and confirms the saved records
  exist.

The same operation is available manually as `learn_from_solve(challenge_id)`.

## Limits

- GitHub API discovery is rate-limited; set `GITHUB_TOKEN` to raise the limit.
- A repository with no stated license keeps `license: "not stated"`; check the
  source before redistributing prose.
- The parser is heuristic. `rejected` usually means no actionable steps, an
  index page, or a stub, not a download failure.
- Static parse failures are common in partial exploit snippets and are recorded
  as unverified, not silently repaired.

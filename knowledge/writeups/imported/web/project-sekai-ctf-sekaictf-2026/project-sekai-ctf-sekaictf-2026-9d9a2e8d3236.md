# Filtered Reality — Author Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFA042729E8C7763`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: web/filtered-reality/solution/writeup.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/web/filtered-reality/solution/writeup.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `deserialization`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

The bot renders only records that have been *sealed* (queued). The queue's sole writer is the admin-ajax action archive_seal_record, which has no capability check — only a nonce. That nonce is printed by an admin_enqueue_scripts handler only when get_current_screen()->id === 'toplevel_page_archive-desk' (the privileged "Reviewer Desk"). A subscriber cannot load that page… but WordPress derives the current screen from PHP_SELF. Requesting, as the logged-in clerk: the raw %0A opens a PATH_INFO break that WordPress folds back into PHP_SELF, so $current_screen->id resolves to toplevel_page_archive-desk on the dashboard a subscriber *can* load. The seal nonce is printed into the response; the cle

## Concept

The bot renders only records that have been *sealed* (queued). The queue's sole writer is the admin-ajax action archive_seal_record, which has no capability check — only a nonce. That nonce is printed by an admin_enqueue_scripts handler only when get_current_screen()->id === 'toplevel_page_archive-desk' (the privileged "Reviewer Desk"). A subscriber cannot load that page… but WordPress derives the current screen from PHP_SELF. Requesting, as the logged-in clerk: the raw %0A opens a PATH_INFO break that WordPress folds back into PHP_SELF, so $current_screen->id resolves to toplevel_page_archive-desk on the dashboard a subscriber *can* load. The seal nonce is printed into the response; the cle

## Objective

Reproduce the documented solution for Filtered Reality — Author Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Link 0 — Reviewer's Seal (the queue bootstrap)
- Running the solver

## Tools

python, file

## Phases

### analysis: Link 0 — Reviewer's Seal (the queue bootstrap)

The bot renders only records that have been *sealed* (queued). The queue's sole writer is the admin-ajax action archive_seal_record, which has no capability check — only a nonce. That nonce is printed by an admin_enqueue_scripts handler only when get_current_screen()->id === 'toplevel_page_archive-desk' (the privileged "Reviewer Desk"). A subscriber cannot load that page… but WordPress derives the current screen from PHP_SELF. Requesting, as the logged-in clerk: the raw %0A opens a PATH_INFO bre

**Expected:** GET /wp-admin/index.php/x%0A/wp-admin/toplevel_page_archive-desk

### exploitation: Running the solver

solver.py (standard library only; helpers filter_chain.py, build_blob.py) drives all five links: clerk login → %0A seal leak → host the CSS/exploit/SXG records → seal them → reconstruct the nonce → inject → in-bot POP blob → keeper forge → read the flag from uploads. Flag: <REDACTED_FLAG>

```bash
cd solution
python3 solver.py --host  --port      # local: --host 127.0.0.1 --port 4000
```

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `web/filtered-reality/solution/writeup.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/web/filtered-reality/solution/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

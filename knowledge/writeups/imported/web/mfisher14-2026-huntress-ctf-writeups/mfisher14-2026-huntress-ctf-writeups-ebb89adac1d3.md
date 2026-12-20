# Day 19 writeups (2026-10-19)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1941BF839C40A9E6`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-19/README.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Not recorded for Day 19. docs/retro/ has day-20/first-bloods.md and day-21/first-bloods.md but no Day 19 file. Neither docs/retro/day-19/retro.md nor docs/retro/day-19/review.md gives another team's time: the review's column "Behind the day's first" measures against our own earliest CORRECT of the day, not the scoreboard. docs/team-solves.md names only our own team member for all 24 modes. docs/improvements.md and challenges/_retro/ hold no Day 19 scoreboard time either. The five standard lane writeups and the three per-challenge web writeups all say "not recorded" in the same column; the day-of overview web-exploitation.md has no such column.

## Concept

Not recorded for Day 19. docs/retro/ has day-20/first-bloods.md and day-21/first-bloods.md but no Day 19 file. Neither docs/retro/day-19/retro.md nor docs/retro/day-19/review.md gives another team's time: the review's column "Behind the day's first" measures against our own earliest CORRECT of the day, not the scoreboard. docs/team-solves.md names only our own team member for all 24 modes. docs/improvements.md and challenges/_retro/ hold no Day 19 scoreboard time either. The five standard lane writeups and the three per-challenge web writeups all say "not recorded" in the same column; the day-of overview web-exploitation.md has no such column.

## Objective

Reproduce the documented solution for Day 19 writeups (2026-10-19) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
cd ~/huntress-ctf && .venv/bin/python -I -c '
import json, glob, datetime, zoneinfo
et = zoneinfo.ZoneInfo("America/New_York")
rows = []
for p in glob.glob("challenges/day-19/*/**/result.json", recursive=True) + glob.glob("challenges/day-0[123]/web-exploitation-*/**/result.json", recursive=True):
    at = json.load(open(p))["solved_by"]["at"]
    t = datetime.datetime.fromisoformat(at.replace("Z", "+00:00")).astimezone(et)
    rows.append((t.strftime("%H:%M:%S.%f")[:-3], "/".join(p.split("/")[2:-1])))
for r in sorted(rows): print(*r)
'
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
cd ~/huntress-ctf && grep -rhoE '"result": *"[A-Za-z_]+"' challenges/day-19 \
  challenges/day-0[123]/web-exploitation-* --include=verdicts.jsonl | sort | uniq -c
```

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-19/README.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

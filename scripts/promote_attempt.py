#!/usr/bin/env python3
"""Promote a solved attempt into a reviewed, optionally tested skill.

Usage:
  promote_attempt.py --attempt attempt.json
  promote_attempt.py --name "Whitespace stego" --category stego \
      --command "python3 solve.py" --evidence "flag=..." --test --activate

The attempt JSON fields: challenge_id, category, name, commands[], evidence,
outcome, notes.
"""
from __future__ import annotations
import argparse, hashlib, json, re, sqlite3, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = Path('/root/.local/share/ctf-hunter-mcp/knowledge.db')
SKILLS = ROOT / 'skills' / 'generated'
REPORTS = ROOT / 'reports' / 'promotions'


def slug(s: str) -> str:
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:70]


def ensure_table(conn):
    conn.execute("""CREATE TABLE IF NOT EXISTS technique_candidates (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, category TEXT, slug TEXT UNIQUE,
        commands_json TEXT, evidence TEXT, challenge_id TEXT,
        status TEXT, created_at TEXT, tested_at TEXT, test_output TEXT
    )""")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--attempt')
    ap.add_argument('--name'); ap.add_argument('--category')
    ap.add_argument('--command', action='append', default=[])
    ap.add_argument('--evidence', default='')
    ap.add_argument('--challenge-id', default='')
    ap.add_argument('--test', action='store_true')
    ap.add_argument('--activate', action='store_true')
    ap.add_argument('--force', action='store_true')
    args = ap.parse_args()

    if args.attempt:
        a = json.loads(Path(args.attempt).read_text())
    else:
        a = {'challenge_id': args.challenge_id, 'category': args.category,
             'name': args.name, 'commands': args.command,
             'evidence': args.evidence, 'outcome': 'solved'}
    name = (a.get('name') or '').strip()
    cat = (a.get('category') or 'misc').strip()
    if not name:
        sys.exit('name is required')
    s = slug(name)
    dest = SKILLS / cat / f'{s}.md'
    if dest.exists() and not args.force:
        print(json.dumps({'ok': True, 'skipped': 'exists', 'path': str(dest)}))
        return
    commands = [c for c in (a.get('commands') or []) if c.strip()]
    tested = False
    output = ''
    if args.test and commands:
        outs = []
        ok = True
        for c in commands:
            try:
                r = subprocess.run(c, shell=True, capture_output=True, text=True, timeout=60)
                outs.append({'command': c, 'exit': r.returncode, 'stdout': r.stdout[-1000:], 'stderr': r.stderr[-1000:]})
                ok = ok and r.returncode == 0
            except Exception as e:
                outs.append({'command': c, 'exit': -1, 'error': str(e)}); ok = False
        tested = ok; output = json.dumps(outs)[:4000]
    active = bool(args.activate and tested)
    front = f"""---
id: {s}
name: {name}
description: Promoted from a solved attempt.
category: {cat}
triggers: []
tools: []
artifacts: []
requires: [attachment]
auto: {str(active).lower()}
trusted: {str(active).lower()}
priority: 60
network: false
validation: {'tested' if tested else 'imported'}
source_type: promoted_attempt
---

# {name}

> Promoted from attempt `{a.get('challenge_id','')}`. {'Commands tested successfully.' if tested else 'Draft: review and test before activation.'}

## Evidence

{a.get('evidence','')}

## Commands

"""
    body = front + '\n'.join(f'```bash\n{c}\n```' for c in commands) + '\n'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(body, encoding='utf-8')
    conn = sqlite3.connect(DB); ensure_table(conn)
    with conn:
        conn.execute("""INSERT INTO technique_candidates
            (name,category,slug,commands_json,evidence,challenge_id,status,created_at,tested_at,test_output)
            VALUES (?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT(slug) DO UPDATE SET status=excluded.status, tested_at=excluded.tested_at, test_output=excluded.test_output""",
            (name, cat, s, json.dumps(commands), a.get('evidence',''), a.get('challenge_id',''),
             'active' if active else ('tested' if tested else 'draft'),
             time.strftime('%Y-%m-%dT%H:%M:%S+00:00'), time.strftime('%Y-%m-%dT%H:%M:%S+00:00') if tested else None, output))
    conn.close()
    REPORTS.mkdir(parents=True, exist_ok=True)
    (REPORTS / f'{s}.json').write_text(json.dumps({'name': name, 'category': cat, 'skill': str(dest), 'tested': tested, 'active': active, 'commands': commands}, indent=2))
    print(json.dumps({'ok': True, 'skill': str(dest), 'tested': tested, 'active': active}))


if __name__ == '__main__':
    main()

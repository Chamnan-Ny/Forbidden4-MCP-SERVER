#!/usr/bin/env python3
"""Run a repeatable CTF benchmark and record solved/time/cost proxies.

Manifest format:
[
  {"id":"hacklido-png","category":"stego","path":"/mnt/hgfs/CTF/Hacklido/challenge.png",
   "flag_regex":"HackCTF\\\\{[^}]+\\\\}"}
]

Agent command template may use {path} and {id}. It runs in a shell.
Example baseline:
  --agent-cmd "grep -a -h -oE 'HackCTF\\{[^}]+\\}' {path} | head -1"
"""
from __future__ import annotations
import argparse, hashlib, json, re, subprocess, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--manifest', required=True)
    ap.add_argument('--agent-cmd', required=True)
    ap.add_argument('--trials', type=int, default=1)
    ap.add_argument('--timeout', type=int, default=120)
    ap.add_argument('--out', default='')
    args = ap.parse_args()

    tasks = json.loads(Path(args.manifest).read_text())
    outdir = ROOT / 'reports' / 'benchmarks'
    outdir.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime('%Y%m%d-%H%M%S')
    outpath = Path(args.out) if args.out else outdir / f'benchmark-{stamp}.json'
    results = []
    for task in tasks:
        regex = re.compile(task.get('flag_regex', r'[A-Za-z0-9_]+\\{[^}]+\\}'))
        for trial in range(args.trials):
            cmd = args.agent_cmd.replace('{path}', task['path']).replace('{id}', task['id'])
            t0 = time.time()
            try:
                r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=args.timeout)
                out = (r.stdout or '') + '\n' + (r.stderr or '')
                code = r.returncode
            except subprocess.TimeoutExpired as e:
                out = (e.stdout or '') + '\n' + (e.stderr or '') if isinstance(e.stdout, str) else ''
                code = -1
            elapsed = round(time.time() - t0, 3)
            m = regex.search(out)
            results.append({
                'id': task['id'], 'category': task.get('category', ''),
                'trial': trial + 1, 'solved': bool(m),
                'flag': m.group(0) if m else '',
                'elapsed_s': elapsed, 'exit': code,
                'output_sha256': hashlib.sha256(out.encode()).hexdigest(),
                'output_tail': out[-1000:],
            })
    solved = sum(1 for x in results if x['solved'])
    by_cat = {}
    for x in results:
        c = by_cat.setdefault(x['category'], {'total': 0, 'solved': 0})
        c['total'] += 1; c['solved'] += int(x['solved'])
    report = {
        'manifest': str(args.manifest), 'agent_cmd': args.agent_cmd,
        'trials': args.trials, 'total_runs': len(results),
        'solved_runs': solved, 'solve_rate': round(solved / len(results), 4) if results else 0,
        'by_category': by_cat, 'results': results,
    }
    outpath.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps({k: report[k] for k in ('total_runs', 'solved_runs', 'solve_rate', 'by_category')}, indent=2))
    print('report', outpath)


if __name__ == '__main__':
    main()

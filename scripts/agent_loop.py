#!/usr/bin/env python3
"""Minimal Planner -> Executor -> Verifier for a single challenge path."""
from __future__ import annotations
import argparse, json, re, subprocess, time
from pathlib import Path

FLAG_RE = re.compile(r'[A-Za-z0-9_]{2,40}\{[^{}\n]{4,200}\}')


def classify(path: Path, forced: str = '') -> str:
    if forced and forced != 'auto':
        return forced
    ext = path.suffix.lower()
    if ext in {'.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp'}:
        return 'stego'
    if ext in {'.wav', '.mp3', '.flac'}:
        return 'stego'
    if ext in {'.pcap', '.pcapng'}:
        return 'forensics'
    if ext in {'.py', '.sage'}:
        return 'crypto'
    if ext in {'.zip', '.tar', '.gz', '.7z'}:
        return 'forensics'
    if ext in {'.html', '.js', '.php'}:
        return 'web'
    if ext in {'.exe', '.elf', '.bin'} or path.stat().st_mode & 0o111:
        return 'reverse'
    return 'misc'


def plan(path: Path, cat: str):
    steps = [('identify', f'file {path}'), ('strings', f"strings -a {path} | head -200")]
    if cat == 'stego':
        steps += [('zsteg', f'zsteg -a {path} 2>/dev/null | head -40'),
                  ('metadata', f'exiftool {path} 2>/dev/null | head -40')]
    elif cat == 'web':
        steps += [('source', f'grep -a -nE "flag|secret|base64|token" {path} | head -30')]
    elif cat == 'crypto':
        steps += [('numbers', f'grep -a -nE "0x[0-9a-fA-F]{{8,}}|[0-9]{{8,}}" {path} | head -30')]
    elif cat == 'reverse':
        steps += [('symbols', f'nm -C {path} 2>/dev/null | head -40')]
    elif cat == 'forensics':
        steps += [('carve', f'binwalk {path} 2>/dev/null | head -30')]
    steps.append(('flag-scan', f"grep -a -h -oE '[A-Za-z0-9_]{{2,40}}\\{{[^}}]{{4,200}}\\}}' {path} 2>/dev/null | sort -u | head -10"))
    return steps


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--path', required=True)
    ap.add_argument('--category', default='auto')
    ap.add_argument('--timeout', type=int, default=30)
    ap.add_argument('--out', default='')
    args = ap.parse_args()
    path = Path(args.path)
    cat = classify(path, args.category)
    steps = plan(path, cat)
    observations, candidates = [], []
    for name, cmd in steps:
        t0 = time.time()
        try:
            r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=args.timeout)
            out = (r.stdout or '') + (r.stderr or '')
            code = r.returncode
        except Exception as e:
            out, code = str(e), -1
        hits = [m.group(0) for m in FLAG_RE.finditer(out)]
        for h in hits:
            candidates.append({'flag': h, 'evidence': name, 'command': cmd, 'snippet': out[-300:]})
        observations.append({'step': name, 'command': cmd, 'exit': code, 'elapsed': round(time.time()-t0,2), 'hits': hits, 'tail': out[-500:]})
    report = {'path': str(path), 'category': cat, 'steps': observations,
              'candidates': candidates, 'verified': False,
              'note': 'Candidates are unverified until platform acceptance.'}
    out = Path(args.out) if args.out else Path('reports/agent_runs') / f"run-{int(time.time())}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps({'category': cat, 'candidates': len(candidates), 'flags': [c['flag'] for c in candidates], 'report': str(out)}, indent=2))


if __name__ == '__main__':
    main()

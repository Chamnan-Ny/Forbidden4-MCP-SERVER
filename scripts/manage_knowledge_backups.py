#!/usr/bin/env python3
"""Compress and retire old knowledge.db backups according to a simple policy.

Policy: keep the newest --keep backups and any backup younger than --days days;
retire the rest. Dry-run by default; use --apply to change files.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

DEFAULT_DATA_DIR = Path.home() / ".local" / "share" / "ctf-hunter-mcp"


def find_backups(data_dir: Path) -> list[Path]:
    patterns = ("knowledge.db.pre-*.bak", "knowledge.db.pre-*.bak.zst",
                "knowledge.db.bak", "knowledge.db.bak.zst")
    found: list[Path] = []
    for pattern in patterns:
        found.extend(data_dir.glob(pattern))
    return sorted(found, key=lambda path: path.stat().st_mtime, reverse=True)


def retention_plan(paths: list[Path], *, keep: int = 2, days: int = 14,
                   now: float | None = None) -> tuple[list[Path], list[Path]]:
    now = time.time() if now is None else now
    kept: set[Path] = set(paths[: max(0, keep)])
    for path in paths:
        if now - path.stat().st_mtime < days * 86400:
            kept.add(path)
    return [path for path in paths if path in kept], [path for path in paths if path not in kept]


def compress_backups(paths: list[Path], *, apply: bool) -> list[dict]:
    zstd = shutil.which("zstd")
    results: list[dict] = []
    for path in paths:
        if path.suffix != ".bak":
            continue
        if not zstd:
            results.append({"path": str(path), "action": "skip", "reason": "zstd not installed"})
            continue
        target = path.with_name(path.name + ".zst")
        results.append({"path": str(path), "target": str(target), "action": "compress" if apply else "would-compress"})
        if apply:
            subprocess.run([zstd, "-T0", "-10", "--rm", "-q", str(path)], check=True)
    return results


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", default=str(DEFAULT_DATA_DIR))
    parser.add_argument("--keep", type=int, default=2)
    parser.add_argument("--days", type=int, default=14)
    parser.add_argument("--compress", action="store_true")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    data_dir = Path(args.data_dir).expanduser()
    backups = find_backups(data_dir)
    if not backups:
        print("no knowledge.db backups found")
        return 0
    if args.compress:
        for item in compress_backups(backups, apply=args.apply):
            print(item)
        backups = find_backups(data_dir)
    kept, retired = retention_plan(backups, keep=args.keep, days=args.days)
    for path in kept:
        print(f"KEEP   {path}")
    for path in retired:
        print(f"RETIRE {path}")
        if args.apply:
            path.unlink()
    if not args.apply:
        print("dry run: pass --apply to compress/delete")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

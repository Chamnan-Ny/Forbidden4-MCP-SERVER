#!/usr/bin/env python3
"""Download faster-whisper models into a cache directory.

The audio profile image keeps model weights out of the image layers. Mount the
cache at /opt/whisper (SolverRunner does this automatically for
``$CTF_HUNTER_CACHE_DIR/whisper``) or run this helper in the audio image:

    docker run --rm -v ~/.cache/ctf-hunter-mcp/whisper:/opt/whisper \
        ctf-hunter-solver:audio fetch-whisper-models

No audio is uploaded.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

MODELS = ("base.en", "small.en")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dest",
        default="/opt/whisper",
        help="Destination directory (default: /opt/whisper)",
    )
    parser.add_argument(
        "--models",
        nargs="+",
        default=list(MODELS),
        choices=list(MODELS),
        help="Models to download (default: base.en small.en)",
    )
    args = parser.parse_args()
    dest = Path(args.dest)
    dest.mkdir(parents=True, exist_ok=True)
    try:
        from huggingface_hub import snapshot_download
    except Exception as exc:  # pragma: no cover - environment check
        print(f"huggingface_hub unavailable: {exc}", file=sys.stderr)
        return 2
    for name in args.models:
        target = dest / name
        target.mkdir(parents=True, exist_ok=True)
        print(f"downloading Systran/faster-whisper-{name} -> {target}")
        snapshot_download(
            repo_id=f"Systran/faster-whisper-{name}",
            local_dir=str(target),
            local_dir_use_symlinks=False,
        )
        print(f"ready: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Run the reproducible write-up retrieval-quality benchmark."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ctf_hunter_mcp.retrieval_benchmark import run_benchmark  # noqa: E402

if __name__ == "__main__":
    print(json.dumps(run_benchmark(), indent=2))

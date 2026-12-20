#!/usr/bin/env python3
"""Local faster-whisper transcription for CTF audio challenges.

Model weights are mounted at /opt/whisper/{base.en,small.en} (the host cache
is ``$CTF_HUNTER_CACHE_DIR/whisper``; SolverRunner mounts it read-only). They
can also be placed in another directory and passed via --model. No audio is
uploaded.
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path


def resolve_model(value: str) -> str:
    path = Path(value).expanduser()
    if path.is_dir():
        return str(path)
    baked = Path("/opt/whisper") / value
    if baked.is_dir():
        return str(baked)
    return value  # let faster-whisper try its own cache/download


def main() -> int:
    parser = argparse.ArgumentParser(description="Transcribe an audio file locally with faster-whisper.")
    parser.add_argument("audio", help="Audio file (any format ffmpeg can decode)")
    parser.add_argument("--model", default=os.environ.get("WHISPER_MODEL", "small.en"),
                        help="Cached model name (base.en, small.en) or a model directory")
    parser.add_argument("--language", default="en")
    parser.add_argument("--beam-size", type=int, default=5)
    parser.add_argument("--vad", action="store_true", help="Enable VAD filtering")
    args = parser.parse_args()

    try:
        from faster_whisper import WhisperModel
    except Exception as exc:  # pragma: no cover - environment check
        print(f"faster-whisper unavailable: {exc}", file=sys.stderr)
        return 2

    model_path = resolve_model(args.model)
    try:
        model = WhisperModel(model_path, device="cpu", compute_type="int8")
        segments, info = model.transcribe(
            args.audio,
            language=args.language,
            beam_size=args.beam_size,
            vad_filter=args.vad,
            condition_on_previous_text=False,
        )
    except Exception as exc:
        print(f"transcription failed: {exc}", file=sys.stderr)
        return 1

    print(f"# model={model_path} language={info.language} prob={info.language_probability:.3f}")
    for segment in segments:
        print(f"[{segment.start:.2f}-{segment.end:.2f}] {segment.text.strip()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

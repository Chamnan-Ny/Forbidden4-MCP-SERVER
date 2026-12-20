#!/usr/bin/env python3
"""Train the compact write-up category model (TF-IDF unigrams + logistic regression).

Training is offline and needs scikit-learn; runtime inference uses only the
exported JSON weights with the Python standard library.

Example:
  python scripts/train_writeup_classifier.py \
      --corpus /root/ctf-events/ingest_batches \
      --output src/ctf_hunter_mcp/writeup_category_model.json
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ctf_hunter_mcp.playbooks import split_front_matter  # noqa: E402

MIN_ABS_WEIGHT = 0.2


def load_corpus(pattern: str) -> list[tuple[str, str]]:
    samples: list[tuple[str, str]] = []
    for filename in sorted(glob.glob(pattern, recursive=True)):
        raw = Path(filename).read_text(encoding="utf-8", errors="ignore")
        meta, body = split_front_matter(raw)
        label = str(meta.get("category") or "").strip().lower()
        if not label:
            label = Path(filename).parent.name.lower()
        if label and body.strip():
            samples.append((label, body[:20000]))
    return samples


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--corpus", default="/root/ctf-events/ingest_batches/**/*.md")
    parser.add_argument("--output", default=str(ROOT / "src/ctf_hunter_mcp/writeup_category_model.json"))
    parser.add_argument("--holdout", type=float, default=0.25)
    args = parser.parse_args()

    try:
        from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
        from sklearn.linear_model import LogisticRegression
    except ImportError as exc:  # pragma: no cover - training-only dependency
        raise SystemExit("scikit-learn is required for training") from exc

    import random
    import numpy as np

    samples = load_corpus(args.corpus)
    if not samples:
        raise SystemExit(f"no labelled markdown found for {args.corpus}")
    random.Random(42).shuffle(samples)
    cut = int(len(samples) * (1 - args.holdout))
    train, test = samples[:cut], samples[cut:]

    pattern = r"(?u)\b[a-z][a-z0-9_]{2,}\b"
    vectorizer = TfidfVectorizer(
        ngram_range=(1, 1), min_df=3, max_features=6000, sublinear_tf=True,
        stop_words="english", token_pattern=pattern,
    )
    x_train = vectorizer.fit_transform([body for _label, body in train])
    y_train = [label for label, _body in train]
    classifier = LogisticRegression(max_iter=1000, alpha=0.25)
    classifier.fit(x_train, y_train)
    classes = [str(item) for item in classifier.classes_]

    # Holdout sanity check (before pruning small weights).
    if test:
        x_test = vectorizer.transform([body for _label, body in test])
        predicted = classifier.predict(x_test)
        accuracy = float(np.mean([p == label for p, (label, _b) in zip(predicted, test)]))
        print(f"holdout accuracy: {accuracy:.3f} on {len(test)} docs ({len(classes)} classes)")

    # Final fit on every labelled sample.
    x_all = vectorizer.fit_transform([body for _label, body in samples])
    y_all = [label for label, _body in samples]
    classifier.fit(x_all, y_all)
    classes = [str(item) for item in classifier.classes_]
    vocabulary = {str(token): int(index) for token, index in vectorizer.vocabulary_.items()}
    idf = [float(value) for value in vectorizer.idf_]
    weights = classifier.coef_
    intercept = [float(value) for value in classifier.intercept_]

    tokens: dict[str, list[float]] = {}
    for token, index in vocabulary.items():
        column = weights[:, index]
        if float(np.max(np.abs(column))) < MIN_ABS_WEIGHT:
            continue
        tokens[token] = [round(idf[index], 5)] + [round(float(value), 5) for value in column]

    model = {
        "version": 1,
        "trained_sources": len(samples),
        "classes": classes,
        "token_pattern": pattern,
        "stopwords": sorted(str(word) for word in ENGLISH_STOP_WORDS),
        "intercept": [round(value, 5) for value in intercept],
        "tokens": tokens,
    }
    output = Path(args.output)
    output.write_text(json.dumps(model, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"wrote {output} ({output.stat().st_size/1024:.0f} KiB, {len(tokens)} tokens, {len(classes)} classes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

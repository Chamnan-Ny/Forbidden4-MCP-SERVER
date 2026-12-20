# Evaluation dataset

`dataset.json` is the manifest of authorized local synthetic evaluation
fixtures across PWN, forensics, reverse, web, crypto, OSINT, misc,
steganography, hybrid, unknown, and multi-stage categories. The `hard` tier
adds single-byte XOR, close-prime RSA Fermat recovery, JWT claims analysis, and
Python charcode reversal fixtures.

Fixtures are generated deterministically by `ctf_hunter_mcp.evaluation`
(`BUILDERS`) inside a disposable workspace; no external network target is
contacted. Run the full suite with:

```bash
.venv/bin/python scripts/run_evaluation.py --tier full --report-dir reports
.venv/bin/python scripts/run_evaluation.py --tier hard --report-dir reports
```

Model-provider benchmarking is separate:
`scripts/benchmark_models.py --profiles config/model_profiles.json`. It calls
the `base_url` endpoints declared in profiles (OpenAI-compatible or Ollama),
never invents results, and can persist outcomes into `model_outcomes`.

See `docs/EVALUATION.md` for metrics, failure analysis, comparison reports, and
the continuous skill-improvement workflow.

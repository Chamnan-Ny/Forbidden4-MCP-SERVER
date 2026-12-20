# Tool, Resource, and Model-Capability Layer

## Tool Capability Manager (`capabilities.py`)

- Inventories known CTF binaries and Python modules that actually exist on the
  host (paths, fixed-argument version probes, categories, operations,
  alternatives). Results are cached under `<data_dir>/capabilities.json` with a
  TTL (`CTF_HUNTER_CAPABILITIES_CACHE_TTL_SECONDS`, default 300) and can be
  refreshed explicitly.
- Never claims a missing tool is installed and never installs anything
  automatically. Missing tools expose static install guidance plus available
  and unavailable alternatives.
- MCP tools:
  - `tool_capabilities(refresh=false, category="")` — available/missing tools,
    versions, categories, operations, alternatives.
  - `tool_alternatives(tool="", include_missing=true)` — alternatives for one
    tool or for every missing tool.
- Skills use `CapabilityManager.missing_for_tools()` during validation and
  activation, so missing requirements lower activation scores and are reported
  with alternatives (for example `binwalk` -> `foremost`/`scalpel`, `tshark` ->
  `tcpdump`/`scapy`, `ROPgadget` -> `ropper`, `z3` -> `python3`/`sympy`).

## Approved tool installation

`install_tool(tool, approve=false, dry_run=true, timeout=300)` (and
`CapabilityManager.install_tool`) implements the approved-install workflow:

1. Re-probe availability (already installed -> no-op).
2. Look up a static allow-listed recipe (`INSTALL_RECIPES`) for apt/pip/gem.
3. Dry-run by default returns the exact argv/package without executing.
4. Execution requires both `approve=true` and
   `CTF_HUNTER_ALLOW_TOOL_INSTALL=true`; commands are argv-only (no shell),
   bounded by timeout, run with a minimal sanitized environment.
5. After exit 0 the capability cache is invalidated and the tool is re-probed
   for path/version. Verified installs are recorded in
   `<data_dir>/installed_tools.json`; failed commands or failed verification
   return explicit `install_failed`/`verification_failed` errors.

## Model-provider benchmark harness (`model_benchmark.py`)

- Profiles may declare `base_url`, `api_style` (`openai`, `ollama`, or
  `anthropic`), and `api_key_env` (the NAME of an environment variable; the
  secret is never stored in profiles or returned in results).
- `call_profile` performs real HTTP calls: OpenAI-compatible
  `/v1/chat/completions`, Anthropic-compatible `/v1/messages`
  (`x-api-key` + `anthropic-version`), or Ollama `/api/chat`, with timeouts,
  response caps, token-usage parsing, and explicit errors for
  missing URL/credentials/non-200.
- `call_with_fallback` tries the profile then its declared fallbacks and enabled
  profiles; records attempts and whether fallback was used.
- `run_model_benchmark` evaluates 8 deterministic local tasks (category
  classification, flag extraction, gcd/modular inverse, base64 decode), computes
  per-profile accuracy, call-success rate, fallback usage, latency, tokens,
  estimated cost, ranking, and optionally persists outcomes into
  `model_outcomes` for adaptive routing.
- `load_opencode_profiles()` / `--from-opencode` discovers configured OpenCode
  providers/models (OpenAI/Anthropic/Ollama), loads keys into process-local env
  vars, and redacts them from reports. `load_env_profiles()` / `--from-env`
  discovers standard provider env vars (`OPENAI_API_KEY`,
  `ANTHROPIC_API_KEY`, `DEEPSEEK_API_KEY`, `OLLAMA_HOST`, or
  `CTF_HUNTER_MODEL_BASE_URL` + `CTF_HUNTER_MODEL_NAME` +
  `CTF_HUNTER_MODEL_API_KEY`) and references env-var names without copying
  secrets. The optional verification reviewer falls back to env-discovered
  profiles when no file profile is configured.
- Optional second-opinion verification reviewer: `model_review_candidate()`
  calls a configured provider profile through `call_with_fallback` only when
  `CTF_HUNTER_MODEL_REVIEW_ENABLED=true`; it reports advisory agree/disagree
  verdicts and never auto-accepts a flag.
- CLI: `scripts/benchmark_models.py --profiles ... [--from-opencode]
  [--from-env] [--opencode-provider NAME] [--model-filter TEXT]
  [--profile NAME] [--max-tasks N] [--record-db path]`.
  MCP tool: `benchmark_model_profiles`. Unit tests exercise OpenAI, Ollama, and
  Anthropic-compatible HTTP paths against a local mock server. A live probe
  against the environment's configured Laalaa gateway
  (`benchmarks/results/model-benchmark-opencode-live.json`) discovered/loaded
  the profile and got `HTTP 401 authentication_error: This API key has expired`,
  so no live model-quality result is claimed.

## Tool profiles (`CTF_HUNTER_TOOL_PROFILE`)

- `full` (default) exposes all 319 tools; `core` exposes the curated 102-tool
  orchestration/knowledge/ingestion/execution surface; `deferred` exposes those
  102 plus `call_deferred_tool` (103 visible); `lite` exposes 45 workflow
  essentials plus `call_deferred_tool` (46 visible).
- `search_tool_catalog` still searches the full catalog and marks hidden tools
  with `deferred: true` / `invoke_with: call_deferred_tool`.
- `call_deferred_tool(name, arguments)` validates keyword arguments and invokes
  the original tool; explicit hide patterns and internal tools are never added
  to the deferred registry. Effect: 103 visible tools (`deferred`) or 46
  (`lite`) instead of 319 while all functionality remains reachable.
- `get_server_status().tool_catalog` reports the active profile, hidden count,
  `deferred_count`, and gateway name.

## Resource monitoring and adaptive budgets

`resource_snapshot()` reads CPU count, load average, `/proc/meminfo` available
memory, data-disk free space, active runs, and Docker binary availability.
`recommended_budget()` scales techniques/time with classifier complexity
(easy/medium/hard/expert), artifact count, CPU, available memory, disk space,
and configured caps; low memory/disk reduces parallelism.

MCP tools:
- `resource_status()` — current host/resource snapshot.
- `adaptive_budget(challenge_id="", complexity="", artifact_count=0)` —
  recommended `SolveBudget` fields with rationale.
- `start_autonomous_solve(..., adaptive=true)` uses the recommendation for
  unspecified (`0`) budgets; explicit values still override.
- `generate_solving_strategy` includes `recommended_budget` in its output.

## Model Router (`model_router.py`)

`ctf-hunter` runs inside an MCP host that owns the actual model connection, so
the router is explicit about being a **routing and telemetry layer**, not a
hidden provider client. Multiple profiles are declared in
`CTF_HUNTER_MODEL_PROFILES_FILE` (example:
`config/model_profiles.example.json`):

```json
{
  "profiles": {
    "deep-reasoner": {
      "provider": "openai-compatible",
      "model": "strong-reasoning-model-id",
      "capabilities": ["reasoning", "systems", "code", "mathematical", "long_context", "planning", "verification"],
      "context_window": 200000,
      "cost_in_per_mtok": 3.0,
      "cost_out_per_mtok": 15.0,
      "speed_tier": "strong",
      "fallbacks": ["fast-router"],
      "enabled": true
    }
  }
}
```

- `requirements_for(task_type, complexity, category, context_tokens)` maps
  tasks/categories/complexity to capability vectors: easy recon -> `fast`;
  exploitation -> `reasoning+systems+code` (+`long_context` for hard/expert);
  cryptanalysis -> `reasoning+mathematical`; multi-stage/hybrid/investigation ->
  `reasoning+long_context+planning`; verification -> `reasoning+verification`.
- `route()` ranks enabled profiles by capability compatibility, context window
  fit, recorded `model_outcomes` success rate, speed tier, and cost (a `cost`
  budget mode weights cost more), then builds a primary + declared fallbacks +
  remaining compatible chain. Missing requirements/context overflow produce
  warnings and compatible fallbacks. If no profile file exists the result is
  explicitly `configured: false` (host keeps model choice).
- `record_model_outcome` persists runs, successes, tokens, and durations in
  `model_outcomes`; `model_router_status` exposes profiles + outcome stats.
- Planner `strategy()` includes an advisory `model_route` for the challenge
  classification/complexity.
- MCP tools: `model_router_status`, `route_model`, `record_model_outcome`.

## Context and memory interactions

- Investigation state, hypotheses, artifacts, skills, and findings persist in
  SQLite and are loaded selectively (bounded lists, compact summaries).
- `generate_solving_strategy`, `investigation_status`, and evaluation reports
  avoid dumping entire corpora; full bodies are fetched only for selected
  skills/playbooks.
- `start_autonomous_solve(resume=true)` + investigation checkpoints resume
  interrupted work without repeating successful techniques.

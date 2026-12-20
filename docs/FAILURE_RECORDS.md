# Challenge-scoped failure records

Failure records capture **why a solving approach did not work on one
challenge**. They are evidence, not reusable techniques. A failure never
changes a playbook's validation status, never enters the technique index, and
never becomes a universal rule.

## What a record contains

| Field | Meaning |
|---|---|
| `failure_id` | Deterministic `FAIL-...` ID derived from challenge, technique, and ruling evidence. Re-recording the same dead end updates it. |
| `challenge_id` | Required. The challenge the failure belongs to. |
| `challenge_name`, `challenge_category`, `challenge_description` | Snapshot of the challenge context, so the record is readable even if the challenge database is reset. |
| `technique` | Required. The approach that was attempted. |
| `technique_id`, `playbook_id` | Optional links to an internal or stored technique. |
| `why_relevant` | Why the approach looked applicable. |
| `evidence_ruled_out` | Required. The artifact, response, command output, or observation that ruled it out. |
| `tools` | Tools used during the attempt. |
| `next_approach` | What was tried next. |
| `scope` | Always `challenge`. |
| `status` | `dead_end` (default), `superseded`, or `reopened`. Only `dead_end` records are checked. |
| `conditions_hash` | Fingerprint of the challenge inputs at ruling time: normalized description, category, target, hints, and attachment hashes. Used to decide whether a retry is reasonable. |
| `created_at`, `updated_at` | Lifecycle timestamps; `created_at` is preserved across updates. |

Free-text fields are passed through `redact_sensitive`, so flags, passwords,
tokens, and private keys are not stored.

## MCP tools

### Record a dead end

```python
record_failure(
    challenge_id="ch-abc123",
    technique="JWT alg=none",
    why_relevant="The token header advertised alg none and the app accepted unsigned tokens elsewhere.",
    evidence_ruled_out="Every alg=none request returned HTTP 401; the verifier requires HS256.",
    tools=["jwt_tool", "curl"],
    next_approach="Try a weak HMAC secret against HS256.",
    challenge_name="JWT Login",
    category="web",
)
```

The challenge name, category, and description are filled from the challenge
database when omitted.

### List records

```python
list_failures(challenge_id="ch-abc123")
list_failures(technique="JWT")
list_failures(query="401", status="")   # include superseded/reopened
```

### Check before retrying

```python
check_dead_ends(
    challenge_id="ch-abc123",
    technique="JWT alg=none",
)
```

Returns:

```json
{
  "ok": true,
  "dead_end": true,
  "matches": [
    {
      "failure_id": "FAIL-...",
      "same_challenge": true,
      "advisory_only": false,
      "match_reasons": ["same challenge", "technique match: JWT alg=none"],
      "why_relevant": "...",
      "evidence_ruled_out": "...",
      "next_approach": "..."
    }
  ],
  "warnings": [
    "Known dead end for this challenge; do not repeat it without new evidence.",
    "This challenge already ruled out JWT alg=none: ... Next approach tried: ..."
  ],
  "scope_note": "Failure records are challenge-scoped. ..."
}
```

### Retrieval with dead-end context

```python
retrieve_playbooks(
    query="base64 decode",
    challenge_id="ch-abc123",
)
```

The response keeps the normal `playbooks` list and adds `known_dead_ends`,
`dead_end_warnings`, and `dead_end` for that challenge. Without a challenge ID,
no failure records are attached.

### Lifecycle

```python
update_failure_status(failure_id="FAIL-...", status="superseded")
```

Use `superseded` when new evidence invalidates the old ruling, or `reopened`
when the approach is worth testing again. History is preserved; only
`dead_end` records participate in `check_dead_ends`.

## Scope rules

- **Same challenge:** a strong technique/evidence match can set
  `dead_end=true` and produce a blocking warning.
- **Different challenge:** the match is returned with
  `advisory_only=true`, `dead_end=false`, and a warning that it is not a
  universal rule. It never blocks the technique.
- **No challenge ID:** all matches are advisory.
- **Different technique on the same challenge:** unless the technique terms or
  ruling evidence overlap, the record is not treated as a dead end.

## Planner integration

`retrieve_for_challenge` adds three keys:

- `known_dead_ends` — same-challenge failure records, up to three.
- `dead_end_warnings` — human-readable warnings for those records.
- `dead_end` — true only for a specific dead-end check, not for general
  challenge context.

`generate_solving_strategy` surfaces the same fields plus:

- `dead_end_decisions` — every planned technique with `action` (`skip`,
  `retry`, or `none`), `reason`, `failure_id`, `evidence`, and conditions
  metadata.
- `dead_end_avoided` — every planned technique that will be skipped, not only
  the `next_action` prefix.
- `dead_end_retries` — planned techniques that matched a dead end but are
  retried because conditions changed or `resume_failed_techniques` is enabled.
- `next_action` — the first planned technique whose action is not `skip`.

### Execution-time avoidance

`SolveEngine.run()` resolves dead ends once per challenge before Phase 1 and
again before Phase 2. A skip creates a persisted `steps` row with status
`skipped`, a human-readable summary, and `output_json.dead_end` containing the
failure ID, evidence, and reason. The technique is not executed. The run
progress carries:

- `dead_end_conditions_hash`
- `dead_end_decisions`
- `dead_end_skips`
- `dead_end_retries`

Matching is exact: same challenge, exact technique ID/playbook ID or exact
normalized title, and the same `conditions_hash`. It is not a keyword vote and
not a global blacklist.

Retry is allowed when any of these is true:

- the recorded `conditions_hash` differs from the current challenge fingerprint
  (new/changed attachment, description, category, target, or hints),
- the record predates conditions fingerprints and the stored description
  differs,
- `resume_failed_techniques=true`.

A record with no conditions fingerprint is legacy: it skips only when its
stored description is empty or exactly matches the current description;
otherwise it is retried and the reason is reported.

## Separation from reusable knowledge

Failure records live in their own `failure_records` table. They are **not**
written to:

- `documents` (so they never appear in playbook/write-up search),
- `technique_index` (so they never become a reusable technique),
- `knowledge/playbooks/*.json`,
- a playbook's `failure_count`, `negative_results`, or validation status.

The retrieval score no longer subtracts a global penalty for failures recorded
in `attempt_feedback`. Failures remain visible as `attempt_failures` metadata,
but they only affect the challenge that produced them through
`check_dead_ends`.

## Limits

- Recording is explicit. The autonomous engine still records aggregate
  attempt feedback automatically; use `record_failure` when the *reason* and
  *ruling evidence* matter.
- Evidence is required. "It did not work" is not enough to create a dead end.
- Challenge IDs are required because the record is scoped. A failure without a
  challenge would be a universal rule, which this design deliberately avoids.

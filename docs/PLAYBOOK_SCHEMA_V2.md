# Playbook schema v2

Schema v2 is **additive**. Existing records remain valid; missing fields are
filled with defaults at read time and are not written back unless the record is
saved.

Templates:

- `templates/playbook_template_v2.json` — reusable technique
- `templates/playbook_template_challenge_v2.json` — challenge/evidence record

## Why v2

The v1 schema captured a summary and a short step list. That is enough for RAG,
but not enough to reproduce a solve. v2 adds the fields needed for a solver to
decide, execute, observe, and recover.

## Top-level fields

| Field | Purpose |
|---|---|
| `schema_version` | `1.0` for legacy records, `2.0` for records using new fields |
| `record_scope` | `technique`, `challenge`, or `tool` |
| `search_visibility` | `technique`, `evidence`, or `tool` |
| `when.signals` | Artifacts/symptoms that indicate this technique |
| `when.not_for` | Conditions where this is the wrong approach |
| `required_evidence` | Evidence that must exist before starting |
| `prerequisites` / `prerequisite_checks` | Tools, access, installs, and verification commands |
| `steps` | Ordered actions with commands, expected results, evidence, fallbacks |
| `tools` / `tool_details` | Tool names plus version/install/docs |
| `expected_results` | Success criteria, artifacts, confidence |
| `failure_modes` | Symptom → cause → alternative → next technique |
| `verification` | Status, method, independence, evidence, reviewer |
| `difficulty` / `difficulty_rationale` | Level plus why |
| `estimated_time` | Min/max minutes and assumptions |
| `source` | Repository, URL, commit, author, license, retrieval date |
| `validation_status` | `unverified`, `partially_verified`, `verified`, `disputed` |
| `aliases` | Alternate names/search phrases |
| `related_techniques` | Permanent `TECH-...` IDs |
| `secrets_policy` | Scope, live-secret flag, redaction policy, context ref |
| `challenge_context` | Challenge-specific data; never indexed as reusable technique text |
| `quality_flags` | `missing_required_evidence`, `missing_estimated_time`, `possible_secret`, `generic_title`, ... |
| `pending_review` | Review queue entries, including `schema_upgrade` and `secret_redaction` |

## Step fields

| Field | Purpose |
|---|---|
| `order` | 1-based execution order; normalized to be unique |
| `phase` | `recon`, `enumeration`, `analysis`, `exploitation`, `privilege_escalation`, `lateral_movement`, `exfiltration`, `flag_recovery`, `post_exploitation` |
| `title` / `action` | What and why |
| `tools` | Tools used in this step |
| `commands` | List of `{shell, description, expected}`; `command` remains for compatibility |
| `code` / `language` | Code alternative with placeholders |
| `expected` | Observable result confirming progress |
| `evidence` | Artifact/output to retain as proof |
| `success_criteria` | Concrete pass condition |
| `fallback` / `failure_alternatives` | What to do when it fails |
| `timeout_seconds` | Execution bound |
| `next_step` | Next step id |

## Compatibility rules

- `steps` and `phases` remain mirrors of each other.
- `command` remains a string; `commands` is additional.
- `tools` remains a list of strings; `tool_details` is additional.
- `prerequisites` remains a list of strings; `prerequisite_checks` is additional.
- `verification.status/tested/notes/evidence` are unchanged; new keys are optional.
- `technique_id`, `created_at`, `source_urls`, `source_repository`, and
  `validation_status` are preserved by `save_playbook` and merge paths.
- Records without v2 fields normalize with `schema_version=1.0` and v2 defaults;
  they are not rewritten on read.
- Verified records are never overwritten by unverified updates; changes queue in
  `pending_review`.

## Secrets

- Reusable techniques (`record_scope=technique`) must not contain live flags,
  passwords, tokens, private keys, or challenge answers.
- `challenge_context` is the only place for challenge-specific values. It is
  excluded from `playbook_text()` and therefore from FTS indexing.
- `secrets_policy.contains_live_secrets` must be `false` for techniques.
- If the normalizer detects a secret in reusable fields, it adds
  `quality_flags: ["possible_secret"]` and a `pending_review` entry of kind
  `secret_redaction`. It does **not** silently alter the text.
- Imported records are still passed through the existing redaction pipeline.

## Review workflow

Uncertain changes are queued, not applied:

```json
{
  "kind": "schema_upgrade | secret_redaction",
  "fields": ["required_evidence", "estimated_time"],
  "action": "review_schema_upgrade | review_and_move_to_challenge_context",
  "at": "..."
}
```

Use `list_pending_reviews()` to inspect and `resolve_pending_review()` to
acknowledge, dismiss, or apply. Applying a schema upgrade must preserve
`validation_status`, `source_urls`, and `updated_at`; the history is recorded in
the playbook revision snapshot.

## Recommended authoring flow

1. Choose the technique or challenge template.
2. Fill `when`, `required_evidence`, and `prerequisites` first.
3. Write steps with observable `expected` results and explicit fallbacks.
4. Add `verification.method` and `verification.evidence`.
5. Add aliases and related `TECH-...` IDs.
6. Keep secrets in `challenge_context`, never in `description` or `steps`.
7. Save; uncertain material is queued for review.

# Skill Manager (structured skills, dependencies, validation, dynamic activation)

`skill_manager.py` builds a management layer on top of the existing
`SkillStore` index. Skills remain Markdown files with YAML-like frontmatter in
`skills/<category>/`; existing skills keep working unchanged, and new metadata
fields are optional.

## Structured metadata

```yaml
---
id: pwn-ret2libc-advanced
name: Ret2libc with libc leak
description: Recover libc base, resolve system/binsh, build a ROP chain.
category: pwn
version: 1.2.0
level: advanced            # category | technique | advanced
triggers: [ret2libc, rop, libc leak, puts, pop rdi]
tools: [checksec, gdb, ROPgadget, python3]
artifacts: [.elf, .so]
requires: [attachment]
auto: true
trusted: true
priority: 90
network: false
depends_on: [pwn-binary-recon]
references: [skill:pwn-binary-recon, https://example.invalid/libc]
evaluation_status: tested   # unverified | authored | tested | verified
source_type: technique                               # or documentation
source_url: https://github.com/example/skills        # optional attribution
source_license: MIT                                  # optional attribution
created_at: 2026-12-19
updated_at: 2026-12-19
---
## Workflow
...
```

`Skill` (`skills.py`) parses these fields and `SkillStore.sync()` indexes them
into the documents/FTS store. Sync state stores a directory digest over each
file's relative path, size, and mtime, so editing an older skill file still
triggers reindexing even when another file has a newer/future mtime; use
`sync(force=True)` or `scripts/sync_skills.py --force` to rescan
unconditionally. `depends_on` aliases: `depends_on`,
`requires_skills`, `skills`; `references` aliases: `references`, `see_also`.
`source_type`, `source_url`, and `source_license` are preserved in indexed
metadata and exposed in skill summaries for adapted external skills and
non-GitHub documentation syntheses (see `docs/SKILL_RESEARCH_UPGRADE.md`).
All 173 researched skills plus 277 legacy active skills carry a second
keyword-matched dependency on a curated technique anchor (450 of 451 active
skills have two dependencies; the remaining one is the intentional
active-directory anchor depended on by others). Adaptive waves also consume
frontier branches from `attack_tree_plan` (`attack_tree.py`), and independent
frontier branches can be scheduled in bounded parallel.

## Hierarchy

- `level: category` — category-level orientation/recon workflows.
- `level: technique` — a concrete repeatable technique.
- `level: advanced` — specialized chains that may depend on techniques or
  category skills.

`skill_hierarchy(category=...)` groups every indexed skill by category and
level and lists `from -> to` dependency edges.

## Discovery, validation, and dependencies

- `skill_manager_status()` — registry overview (total/active, level/category
  counts, dependency edges, missing dependency count, run totals) and metadata
  samples.
- `skill_validate(skill_id=..., category=..., limit=..., include_ok=...)` —
  validates:
  - missing id/name/description/instructions;
  - invalid `version`, invalid `level`, unknown `requires` entries;
  - missing dependency targets and dependency cycles;
  - broken `skill:<id>` references;
  - duplicate names in a category and duplicate bodies (same content hash);
  - missing tools with available alternative tool names.
- `skill_dependencies(skill_id)` — transitive dependency resolution with
  topological order, missing nodes, edges, and cycle reporting.

Validation never modifies skill files. It reports real missing tools using
`CapabilityManager` (see `docs/AGENT_CAPABILITIES.md`), so a skill that requires
an unavailable binary is flagged with available alternatives and install
guidance instead of silently failing later.

## Dynamic activation

`skill_activate(challenge_id, limit=6, evidence_terms=..., include_dependencies=true)`
(or `SkillManager.activate` from the planner) ranks active (`auto+trusted`)
skills from:

- challenge name/description/category;
- classifier primary + secondary categories + signals;
- attachment names and artifact matching;
- optional evidence terms from findings/clues;
- trigger hit count, priority, validation/evaluation status, recorded success
  and failure rates, and missing-tool penalties.

Selected skills are returned with score breakdown/reasons, missing tools, and
their dependency closure (`selected=false` entries marked `dependency_of`).
Executable dependency skills are also considered by the planner's
`skill_techniques()`. Multiple categories can activate together for hybrid
challenges, and cross-category findings flow through the shared investigation
state (`artifacts`, `artifacts_edges`, `hypotheses`, `findings`, `candidates`).

## Weak skills and continuous improvement

`skill_weaknesses(limit=20)` analyzes persisted `skill_runs` telemetry and
reports skills with repeated failures/low success/low candidate yield,
validation issues such as missing dependencies, and actionable recommendations
(add/refresh a regression fixture, fix flag extraction, repair dependencies,
or disable `auto` until repaired). AI-generated knowledge is never promoted to
the production knowledge base automatically.

## Legacy corpus curation

`scripts/curate_skills.py` non-destructively fills missing structured
frontmatter (`version`, `level`, `depends_on`, `references`, `created_at`,
`updated_at`, `evaluation_status`) across the entire `skills/**/*.md` corpus and
creates 9 category-level `SKILL.md` guides (`<category>-category-overview`,
`auto: false`, `level: category`). Existing metadata and bodies are never
altered; reruns are idempotent. Curated skills depend on their category guide,
giving the hierarchy real dependency edges without forcing overview guides into
automatic planner execution. Dry-run by default; pass `--apply` to write.

`skill_manager_status().overview.metadata_coverage` reports explicit metadata
coverage per field across the indexed corpus.

`scripts/clean_skills.py --apply` then performs a second non-destructive pass:
disambiguates duplicate names within a category by appending a short path hash
suffix (canonical copy unchanged), fills missing triggers from filename/name
tokens, adds the category-guide reference where `references` is empty, and moves
unavailable tools from required `tools` into `optional_tools` (so `tools` only
lists tools available in the environment; optional missing tools are reported
as informational `optional_tool_unavailable`, not warnings). Dry-run by default
and idempotent.

## Creating or updating a skill

1. Add a Markdown file under `skills/<category>/` with structured frontmatter
   and a workflow body (headings + fenced executable steps).
2. Run `skill_validate(skill_id="<id>")` (or `sync_skills` then `skill_validate`).
3. Run `skill_activate` on a representative challenge or evaluation fixture.
4. Run `run_skill`/`run_technique` and inspect the result/evidence.
5. Record evaluation outcomes (`scripts/run_evaluation.py` / `skill_weaknesses`).

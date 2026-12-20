---
id: web-category-overview
name: Web category workflow
description: Category-level web workflow for authorized targets: reconnaissance, source/JS review, authentication/JWT, injection, access control, and multi-stage exploitation.
category: web
version: 1.0.0
level: category
triggers: [web, http, sql injection, ssrf, ssti, jwt, authentication, upload]
tools: []
artifacts: []
requires: []
auto: false
trusted: true
priority: 60
network: false
validation: authored
evaluation_status: authored
depends_on: []
references: []
created_at: 2026-12-20
updated_at: 2026-12-20
---
# Web category workflow

## Workflow

1. Scope-lock to the authorized target; map routes, headers, cookies, JS bundles, and API surfaces.
2. Test authentication, session/JWT handling, access control, and conservative injection probes.
3. Chain findings step by step, preserve requests/responses, and verify the flag via the challenge mechanism.

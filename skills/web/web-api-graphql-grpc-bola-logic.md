---
id: web-api-graphql-grpc-bola-logic
name: API security: BOLA/IDOR, GraphQL, gRPC, and business logic
description: "Audit REST/GraphQL/gRPC APIs for broken object authorization, mass assignment, batching/introspection/depth abuse, version drift, and business-logic chains."
category: web
triggers: ["api", "graphql", "grpc", "bola", "idor", "mass assignment", "openapi", "swagger", "business logic", "graphql depth", "rate limit"]
tools: ["python3"]
optional_tools: ["curl", "python3", "grpcurl", "jq", "ffuf"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 87
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, gap-web-api-openapi]
references: [skill:web-category-overview, skill:gap-web-api-openapi]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/NoorQureshi/security-skills"
source_license: "MIT"
---
# API security: BOLA/IDOR, GraphQL, gRPC, and business logic

Use for modern APIs where object-level authorization or workflow state, not
injection, is the main barrier.

## Workflow

1. **Discover the schema**: OpenAPI/Swagger/gRPC reflection/GraphQL
   introspection (or JS bundle/route clues when introspection is disabled).
   Inventory methods/roles/object IDs and hidden fields.
2. **Authorization matrix**: test BOLA/IDOR horizontally and vertically with
   two accounts/tenants; inspect IDs (UUID vs sequential), nested resources,
   bulk endpoints, export filters, and fields returned to lower roles.
3. **Mass assignment/input trust**: add server-controlled fields (role, owner,
   verified, price, status), duplicate parameters, JSON type confusion, null/
   array/object bypass, and HTTP method overrides.
4. **GraphQL**: test alias batching/rate-limit bypass, introspection-disabled
   schema recovery, field-level auth gaps, mutation IDOR, depth/complexity DoS
   (bounded), subscription auth, and federation boundary leaks.
5. **gRPC/WebSocket**: test reflection/auth metadata propagation, streaming
   authorization per message, and method-level authorization gaps.
6. **Business logic**: replay/coupon/refund/state-transition sequences, version
   drift, time-of-check races, and multi-step workflow skips; verify the
   resulting state/flag response.

## Evidence

Capture the before/after object state and the minimal request sequence; do not
alter other users' data beyond authorized lab accounts.

## Research basis

- Source lead: https://github.com/NoorQureshi/security-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Scope check

```python
import shutil

target = "{target}"
optional = ["curl", "python3", "grpcurl", "jq", "ffuf"]
print("target:", target)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```

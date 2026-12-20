---
id: web-graphql-federation-grpc-reflection
name: GraphQL federation and gRPC reflection testing
description: "Enumerate GraphQL federation subgraphs, _service SDL, _entities resolution, and gRPC server reflection/protobuf descriptors; test BOLA, field authorization, injection boundaries, and internal-service pivots."
category: web
triggers: ["graphql federation", "federation", "_entities", "_service", "grpc reflection", "protobuf descriptor", "grpcurl", "apollo router", "subgraph"]
tools: ["python3"]
optional_tools: ["python3", "curl", "grpcurl", "grpc_cli", "jq", "playwright"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, web-api-graphql-grpc-bola-logic]
references: [skill:web-category-overview, skill:web-api-graphql-grpc-bola-logic]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.apollographql.com/docs/federation/"
source_license: "Reference-documentation"
---
# GraphQL federation and gRPC reflection testing

Use against authorized GraphQL/gRPC services.

## Workflow

1. **Enumerate schemas.** For GraphQL federation query `{_service{sdl}}` on each subgraph/router, inspect `@key`/`@external`/`@requires`/`@provides`/`@shareable`, entity resolvers, and `_entities(representations:)`. For gRPC try reflection (`grpcurl -plaintext host:port list`, `describe`) and fetch FileDescriptorProtos; fall back to proto files or endpoint strings from client JS.
2. **Map trust boundaries.** Identify router-to-subgraph headers (`x-user-id`, `authorization`, `x-forwarded-*`), entity resolver joins, gRPC metadata propagation, and internal-only methods exposed via reflection or missing auth interceptors. Check whether `_entities` bypasses router-level authorization or field-level checks.
3. **Test authorization and injection.** Probe BOLA/BFLA across queries/mutations/subscriptions, aliases/fragments/directives, batched requests, nested entity representations, and gRPC methods with tampered IDs/tenants. Test SQL/NoSQL/command/template injection in resolver arguments and protobuf string fields; check introspection/error leakage.
4. **Test federation/gRPC specifics.** Try arbitrary `__typename`/representation keys, cross-subgraph ID confusion, over-fetching via entity joins, gRPC reflection descriptor mismatch, HTTP/2 trailering, and metadata spoofing. For gRPC-Web/transcoding compare REST vs gRPC authorization parity.
5. **Verify.** Prove unauthorized data access or state change with controlled accounts and target IDs; save exact GraphQL operations/gRPC calls, metadata, descriptors, responses, and evidence. Avoid DoS/deep-query abuse beyond a bounded proof.

## Research basis

- Primary reference: https://www.apollographql.com/docs/federation/ and https://grpc.io/docs/guides/reflection/
- Secondary reference: https://graphql.org/learn/ and https://protobuf.dev/programming-guides/proto3/
- Original workflow synthesis; no third-party code or extended text copied.

## Safe target readiness probe

```python
import shutil
from urllib.parse import urlparse

target = "{target}".strip()
parsed = urlparse(target if "://" in target else "http://" + target)
print("target:", parsed.scheme, parsed.netloc)
print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl", "grpcurl", "jq"]})
print("checks: _service{sdl}, _entities representations, gRPC reflection descriptors, metadata auth parity")
```

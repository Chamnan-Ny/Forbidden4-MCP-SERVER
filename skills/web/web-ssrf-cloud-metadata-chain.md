---
id: web-ssrf-cloud-metadata-chain
name: SSRF to cloud metadata and internal pivots
description: "Exploit SSRF and internal-network reachability to reach cloud metadata, IAM credential chains, internal services, and post-auth surfaces."
category: web
triggers: ["ssrf", "imds", "169.254.169.254", "metadata", "gopher", "internal network", "cloud credentials", "blind ssrf"]
tools: ["python3"]
optional_tools: ["python3", "curl", "aws", "gcloud", "az", "nc"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 89
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, challenge-carrotbane-of-my-existence-f4b54d]
references: [skill:web-category-overview, skill:challenge-carrotbane-of-my-existence-f4b54d]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# SSRF to cloud metadata and internal pivots

Use when a server-side request primitive can reach internal hosts or cloud
metadata. Prove reachability before attempting credential use.

## Workflow

1. **Characterize SSRF**: parameter/callback/webhook/proxy/import feature,
   allowed schemes/hosts, response reflection, error messages, redirects, DNS
   rebinding, and whether requests are blind or response-visible.
2. **Map reachable ranges**: localhost/private RFC1918, link-local, IPv6,
   cloud metadata endpoints (`169.254.169.254`, `fd00:ec2::254`, GCP/Azure
   equivalents), internal admin/redis/memcached/Elasticsearch/DB/K8s APIs.
3. **Use correct encodings/schemes**: URL parsing tricks, decimal/hex/octal IPs,
   DNS rebinding, `gopher://` for raw protocols, `file://` if allowed, HTTP
   header/redirect chains, and method switching (GET vs POST).
4. **Cloud chain**: metadata service (respect IMDSv2 token requirement) ->
   instance role credentials -> STS/identity APIs -> reachable buckets/secrets/
   services; validate credentials with minimal read-only calls in authorized
   scope. Do not persist or print secrets in reports.
5. **Pivot internally**: enumerate internal HTTP services/admin panels/queues,
   identify unauthenticated management endpoints or SSRF-to-RCE primitives
   (Redis, Elasticsearch, Docker API), and record each hop proof.
6. **Blind SSRF**: use a managed callback listener or authorized DNS/HTTP
   collector where available; confirm egress and SSRF vs client-side request.

## Evidence

Record exact URL payloads, response/time proofs, metadata token flow, and IAM
identity confirmed with a read-only call. Redact credentials; reference stored
artifacts instead.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Scope check

```python
import shutil

target = "{target}"
optional = ["python3", "curl", "aws", "gcloud", "az", "nc"]
print("target:", target)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```

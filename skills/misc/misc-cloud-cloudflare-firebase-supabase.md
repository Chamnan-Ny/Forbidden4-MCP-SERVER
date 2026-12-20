---
id: misc-cloud-cloudflare-firebase-supabase
name: Cloudflare Workers, Firebase, and Supabase exploitation
description: "Audit Cloudflare Workers/KV/R2/D1, Firebase Auth/Firestore/Storage/Realtime DB security rules, and Supabase RLS/PostgREST/Storage/Edge Functions for auth bypass, tenant leakage, SSRF, and secret exposure."
category: misc
triggers: ["cloudflare workers", "firebase", "firestore", "supabase", "rls", "postgrest", "realtime database", "security rules", "edge function", "service role key"]
tools: ["python3"]
optional_tools: ["python3", "curl", "jq", "node", "firebase", "supabase", "playwright"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, misc-serverless-ci-oidc-trust-abuse]
references: [skill:misc-category-overview, skill:misc-serverless-ci-oidc-trust-abuse]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://developers.cloudflare.com/workers/"
source_license: "Reference-documentation"
---
# Cloudflare Workers, Firebase, and Supabase exploitation

Use only against authorized lab projects or challenge apps using these platforms.

## Workflow

1. **Extract public configuration.** Find Firebase `apiKey`, `authDomain`, `projectId`, `databaseURL`, storage bucket, app IDs, Supabase `url` + anon key, Cloudflare worker routes, KV/R2/D1 bindings, and exposed environment/static bundles. Distinguish public anon keys from privileged service-role/admin keys.
2. **Test Firebase boundaries.** Create/inspect test accounts, check Auth providers/email verification/password reset, then test Firestore/Storage/Realtime Database rules for unauthenticated reads/writes, cross-user path traversal, `allow read, write: if true`, recursive wildcard leaks, and improper custom-claim/admin enforcement. Query REST endpoints (`firestore.googleapis.com`, `identitytoolkit`, RTDB `.json`) directly.
3. **Test Supabase boundaries.** Use the anon key against PostgREST tables, views, RPCs, Storage buckets, and Realtime; determine whether Row Level Security is enabled and predicates enforce tenancy/auth. Probe `rpc` functions, `select=*` column exposure, `or=` filters, storage object policies, and Edge Functions for auth checks/SSRF/secret leakage. Service-role keys are full bypass if exposed.
4. **Test Workers/edge logic.** Inspect routes and bindings; try path normalization/traversal, host/header trust, KV key namespace confusion, D1 SQL injection, R2 bucket listing, `waitUntil`/cache poisoning, and secrets in errors/source maps. Test CORS/auth middleware on all routes.
5. **Verify.** Access or modify controlled second-account/tenant data, or read a protected marker with exact requests/responses; record project URL, rule/RLS predicate, token role/claims, and hash of leaked data. Recommend strict rules, RLS, and key separation.

## Research basis

- Primary reference: https://developers.cloudflare.com/workers/ and https://firebase.google.com/docs and https://supabase.com/docs
- Secondary reference: https://firebase.google.com/docs/rules and https://supabase.com/docs/guides/auth/row-level-security
- Original workflow synthesis; no third-party code or extended text copied.

## Safe readiness probe

```python
import shutil

print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl", "jq", "node", "firebase", "supabase"]})
print("firebase_checks:", ["Auth providers", "Firestore/RTDB/Storage rules", "custom claims", "REST endpoints"])
print("supabase_checks:", ["PostgREST + anon key", "RLS enabled", "RPC functions", "Storage policies", "Edge Functions", "service_role exposure"])
print("evidence: project url, token role/claims, rule/RLS predicate, request/response")
```

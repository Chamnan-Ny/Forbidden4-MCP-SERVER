---
id: forensics-secrets-supply-chain-audit
name: Secrets, dependency, and software supply-chain audit
description: "Find leaked secrets and supply-chain risks across repos, artifacts, CI/CD, SBOMs, dependencies, and package/build provenance."
category: forensics
triggers: ["secret scan", "supply chain", "sbom", "dependency confusion", "typosquatting", "ci/cd security", "package provenance", "leaked key", "git history secrets"]
tools: ["python3"]
optional_tools: ["gitleaks", "trufflehog", "semgrep", "syft", "grype", "python3", "git", "jq"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, forensics-git-history-recovery]
references: [skill:forensics-category-overview, skill:forensics-git-history-recovery]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/D4rkDr4gon/security-agent-skills"
source_license: "Apache-2.0"
---
# Secrets, dependency, and software-supply-chain audit

Use for source repos, artifacts, package manifests, or CI bundles where a
secret/dependency compromise is part of the path.

## Workflow

1. **Secrets and history**: scan current files and git history for cloud keys,
   API tokens, private keys, connection strings, CI secrets, signing keys, and
   high-entropy blobs; verify likely validity/context without using unrelated
   real credentials.
2. **Dependency and build risk**: SBOM/lockfiles, direct vs transitive deps,
   versions/CVEs, typosquatting/dependency confusion, install scripts, git/tarball
   dependencies, private registry scope, pinned hashes/signatures.
3. **Pipeline and release integrity**: workflow permissions/triggers/secret
   exposure, artifact/cache poisoning, provenance/attestation, container image
   layers/secrets, publish tokens, self-hosted runners.
4. **Exploitability**: trace whether a leaked secret or compromised dependency
   can actually reach the target/challenge goal; prove with minimal read-only
   use or local build test.
5. **Report**: secret location/commit (redact value), dependency graph, entry
   point, impact, and remediation.

## Guardrails

Do not publish or use leaked third-party secrets; stay inside the authorized
repo/lab and rotate/avoid live credentials.

## Research basis

- Source lead: https://github.com/D4rkDr4gon/security-agent-skills (Apache-2.0)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["api_key", "secret", "token", "password", "aws_", "private key", "begin rsa", "npm", "pip", "requirements", "package.json", "workflow", "dockerfile"]
optional = ["gitleaks", "trufflehog", "semgrep", "syft", "grype", "python3", "git", "jq"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```

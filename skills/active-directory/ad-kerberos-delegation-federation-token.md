---
id: ad-kerberos-delegation-federation-token
name: Kerberos delegation, RBCD, PKINIT, and federation token abuse
description: "Exploit delegation and ticket paths: Kerberoast/AS-REP, S4U2Self/Proxy, RBCD, Bronze Bit, PKINIT, cross-forest trusts, golden/silver tickets, and ADFS/SAML token signing."
category: active-directory
triggers: ["kerberos", "delegation", "rbcd", "s4u", "pkinit", "bronze bit", "golden ticket", "silver ticket", "adfs", "saml token", "cross forest", "trust key", "ticket forging"]
tools: ["python3"]
optional_tools: ["impacket", "rubeus", "certipy", "bloodhound", "python3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 87
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [active-directory-category-overview, gap-active-directory-delegation]
references: [skill:active-directory-category-overview, skill:gap-active-directory-delegation]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# Kerberos delegation, RBCD, PKINIT, and federation token abuse

Use for identity/ticket-centric AD challenges where the path crosses service
accounts, delegation, trusts, or token signing.

## Workflow

1. **Enumerate prerequisites**: SPNs, `msDS-AllowedToDelegateTo`,
   `msDS-AllowedToActOnBehalfOfOtherIdentity`, unconstrained delegation flags,
   `userAccountControl`/`TRUSTED_TO_AUTH_FOR_DELEGATION`, trusts, PKI, and
   ADFS/Exchange service accounts; collect usable creds/hashes/tickets.
2. **Request/relay tickets**: AS-REP roast (no preauth), Kerberoast, password
   spray within lockout policy, NTLM relay/coercion when appropriate.
3. **Abuse delegation**: constrained S4U2Self/S4U2Proxy, unconstrained
   delegation + coercer, RBCD by writing target's
   `msDS-AllowedToActOnBehalfOfOtherIdentity` then S4U2Proxy; consider Bronze
   Bit/patch status for service tickets; target tier-zero services.
4. **PKINIT/certificate**: use issued/forged certificates (see ADCS skill) to
   obtain TGT; check KDC strong-mapping enforcement.
5. **Forging/federation**: extract krbtgt/trust keys or ADFS token-signing
   material; build golden/silver tickets or SAML tokens with exact claims,
   lifetimes, and PAC/attributes; verify with service access/`klist`.
6. **Verify and document**: ticket hash/serial, KDC/service response, and final
   access proof. Keep ticket lifetimes/scope minimal.

## Guardrails

Only operate in authorized labs; do not forge tickets in real domains outside
scope. Note patch/ticket validation behavior when a path is blocked.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["impacket", "rubeus", "certipy", "bloodhound", "python3"]
print("stage_workflow_ready:", hashlib.sha256(b"ad-kerberos-delegation-federation-token").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```

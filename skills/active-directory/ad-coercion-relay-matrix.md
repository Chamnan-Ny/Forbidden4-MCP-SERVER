---
id: ad-coercion-relay-matrix
name: Windows coercion and NTLM relay matrix
description: "Enumerate and select forced-authentication coercion primitives (EFSRPC/PetitPotam, SpoolSS/PrinterBug, DFSCoerce, ShadowCoerce, MSEven) and relay them to LDAP, SMB, or ADCS HTTP endpoints in an authorized lab."
category: active-directory
triggers: ["coercion", "petitpotam", "printerbug", "dfscoerce", "shadowcoerce", "mseven", "efsrpc", "spoolss", "msrrp", "forced authentication", "ntlm relay", "auth coercion"]
tools: ["python3"]
optional_tools: ["python3", "impacket", "ntlmrelayx", "responder", "petitpotam", "coercer", "certipy", "rubeus"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 90
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [active-directory-category-overview, gap-active-directory-ntlm-relay]
references: [skill:active-directory-category-overview, skill:gap-active-directory-ntlm-relay]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://learn.microsoft.com/en-us/openspecs/windows_protocols/"
source_license: "Reference-documentation"
---
# Windows coercion and NTLM relay matrix

Use only against authorized AD lab targets where you control the relay listener and test accounts.

## Workflow

1. **Find a relay target.** Check LDAP signing/channel binding, SMB signing, and ADCS HTTP endpoints (ESC8) to identify a usable relay destination. A victim account with machine-account or high-privilege context is required for meaningful impact.
2. **Select coercion primitives.** Test unauthenticated or low-privilege RPC methods that make the target authenticate to your listener: EFSRPC (MS-EFSRPC, PetitPotam) via `EfsRpcOpenFileRaw`/`EfsRpcEncryptFileSrv`; SpoolSS (MS-RPRN PrinterBug) via `RpcRemoteFindFirstPrinterChangeNotificationEx`; DFSCoerce (MS-DFSNM); ShadowCoerce (MS-FSRVP); MSEven (MS-EVEN6); and other RPC interfaces. Check patches because many methods are disabled unless allowed.
3. **Stand up capture and relay.** Start a listener/relay (ntlmrelayx/Responder or a custom SMB/HTTP listener) and trigger coercion from the target to the listener IP. Capture the NTLM Type 3 exchange. If relaying to LDAP, use LDAP/S or LDAPS with signing/channel binding checks; to ADCS, relay to `/certsrv/certfnsh.asp` and request a certificate for the machine/user.
4. **Convert access.** From the relayed LDAP write, add a controlled principal to a group or configure RBCD; from ADCS, obtain a PFX and authenticate via PKINIT/Schannel. Verify with directory queries or target login. Record exact RPC interface/method, coercion target, listener, relay target, and resulting access.
5. **Fallbacks.** If anonymous coercion is patched, test authenticated coercion with a controlled domain user, or look for other forced-auth triggers (printer/DFS/EFS) that require authentication. Distinguish relay from hash cracking or SMB signing bypass.

## Guardrails

Do not coerce or relay against production systems or third-party hosts. Keep relays scoped to lab accounts/endpoints.

## Research basis

- Primary reference: https://learn.microsoft.com/en-us/openspecs/windows_protocols/
- Secondary reference: https://learn.microsoft.com/en-us/windows-server/security/windows-authentication/ (NTLM/authentication docs)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe readiness probe

```python
import shutil

print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "ntlmrelayx.py", "petitpotam.py", "certipy", "responder"]})
print("coercion_rpc_interfaces:", ["MS-EFSRPC", "MS-RPRN", "MS-DFSNM", "MS-FSRVP", "MS-EVEN6"])
print("relay_targets_to_check:", ["LDAP signing/channel binding", "SMB signing", "ADCS HTTP /certsrv (ESC8)"])
print("evidence: victim coercion request, NTLM exchange, relay result, access proof")
```

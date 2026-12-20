---
id: ad-dpapi-lsa-credential-extraction
name: DPAPI, LSA secrets, and Windows credential-store forensics
description: "Locate and decrypt DPAPI master keys, Credential Manager/Vault blobs, LSA secrets, and browser secrets using passwords, NTLM hashes, DPAPI_SYSTEM, or domain backup keys in an authorized lab."
category: active-directory
triggers: ["dpapi", "lsa secrets", "credential manager", "master key", "protect folder", "credhist", "lsass", "cryptunprotectdata", "dpapi_system", "windows vault", "dpapi backup key"]
tools: ["python3"]
optional_tools: ["python3", "impacket", "secretsdump.py", "dpapi.py", "mimikatz", "SharpDPAPI", "reged", "volatility3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [active-directory-category-overview, gap-active-directory-dcsync]
references: [skill:active-directory-category-overview, skill:gap-active-directory-dcsync]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://learn.microsoft.com/en-us/windows/win32/api/dpapi/nf-dpapi-cryptprotectdata"
source_license: "Reference-documentation"
---
# DPAPI, LSA secrets, and credential-store forensics

Use on authorized Windows memory/disk artifacts or a controlled AD lab.

## Workflow

1. **Locate DPAPI material.** User master keys live under `%APPDATA%\Microsoft\Protect\<SID>\<GUID>` with a `Preferred` file; machine master keys under `%WINDIR%\System32\Microsoft\Protect\S-1-5-18\`. Credential Manager blobs are under `%LOCALAPPDATA%\Microsoft\Credentials` and `%APPDATA%\Microsoft\Credentials`; Vault data under `Microsoft\Vault`; DPAPI backup keys are held on domain controllers as LSA secrets (`DPAPI_SYSTEM`, domain backup key).
2. **Choose the unlock path.** Decrypt user master keys with the user's plaintext password or NTLM hash (plus SID), or with the domain DPAPI backup key. Decrypt machine master keys using the `DPAPI_SYSTEM` LSA secret (from SYSTEM/SECURITY hives or LSASS memory). Check `CRYPTPROTECT_LOCAL_MACHINE`/`CRYPTPROTECT_SYSTEM` flags to know scope.
3. **Recover LSA secrets offline.** Extract the boot key/SysKey from the SYSTEM hive, decrypt LSA secrets in the SECURITY hive, and inspect `DPAPI_SYSTEM`, service account passwords, machine account password, and scheduled-task credentials. Parse Credential Manager blobs for target/user/secret metadata.
4. **Decrypt application secrets.** Use recovered master keys to decrypt Credential Manager entries, Vault items, RDP credentials, browser login/cookie encryption keys, and application DPAPI blobs. Validate by decrypting a known blob or logging in with a recovered lab credential; do not dump more than required.
5. **Evidence.** Record master-key GUID, SID, protection scope, unlock source (password/hash/backup key/DPAPI_SYSTEM), blob path/hash, and decrypted value. Note whether Credential Guard/LSA protection would block live memory access and whether the artifact came from memory or disk.

## Guardrails

Only use lab credentials and authorized forensic images. Treat recovered secrets as sensitive and redact them in reports.

## Research basis

- Primary reference: https://learn.microsoft.com/en-us/windows/win32/api/dpapi/nf-dpapi-cryptprotectdata
- Secondary reference: https://learn.microsoft.com/en-us/windows-server/security/windows-authentication/credentials-processes-in-windows-authentication and https://learn.microsoft.com/en-us/windows/win32/seccng/cng-dpapi
- Original workflow synthesis; no third-party code or extended text copied.

## Safe readiness probe

```python
import shutil

print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "secretsdump.py", "mimikatz", "dpapi.py"]})
print("locations:", ["%APPDATA%\\Microsoft\\Protect\\<SID>\\", "%WINDIR%\\System32\\Microsoft\\Protect\\S-1-5-18\\", "%LOCALAPPDATA%\\Microsoft\\Credentials\\", "%APPDATA%\\Microsoft\\Vault\\"])
print("unlock_sources:", ["user password/NTLM hash + SID", "domain DPAPI backup key", "LSA DPAPI_SYSTEM secret", "LSASS memory"])
print("evidence: master key GUID, blob path/hash, unlock source, decrypted target")
```

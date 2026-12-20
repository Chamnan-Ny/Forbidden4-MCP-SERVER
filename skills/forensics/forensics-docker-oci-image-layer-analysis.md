---
id: forensics-docker-oci-image-layer-analysis
name: Docker/OCI image layer and container forensics
description: "Inspect docker save/OCI tar images, layer diffs, whiteouts, manifests, config history, and overlay2 directories to recover deleted files, embedded secrets, and supply-chain/malware artifacts."
category: forensics
triggers: ["docker image", "docker save", "oci image", "container image", "overlay2", "image layer", "manifest.json", "whiteout", "container layer", "docker history"]
tools: ["python3"]
optional_tools: ["python3", "docker", "tar", "umoci", "skopeo", "jq", "dive", "manifest-tool"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, gap-forensics-container-memory]
references: [skill:forensics-category-overview, skill:gap-forensics-container-memory]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://docs.docker.com/reference/cli/docker/image/save/"
source_license: "Reference-documentation"
---
# Docker/OCI image layer and container forensics

Use for `docker save` tarballs, OCI image layouts, extracted `/var/lib/docker` overlay2 directories, or Dockerfile/CI artifacts.

## Workflow

1. **Parse the image format.** For a Docker save tar, read `manifest.json` and each config JSON (`config` layer list with `diff_ids`, `history`, `Env`, `Cmd`, `Entrypoint`, `Labels`, `User`, `WorkingDir`); for OCI layout, read `oci-layout`, `index.json`, and blobs. List layer tar members and reconcile layer order. Verify hashes where available.
2. **Analyze layers and whiteouts.** Extract layers in order into a case directory or parse tar metadata without extraction. Whiteout files (`.wh.<name>`) delete lower-layer files and `.wh..wh..opq` marks opaque directories; use them to find deleted/secrets files and command history. Compute per-layer files, sizes, and SHA-256 for artifacts of interest.
3. **Inspect config and build history.** Look for secrets in `ENV`, `ARG`, `LABEL`, image history commands, copied SSH keys/tokens/configs, suspicious base images, entrypoint scripts, cron/systemd/persistence, downloaded binaries, and compromised packages. Check file permissions/setuid/capabilities and architecture.
4. **Container runtime artifacts.** If overlay2/container metadata is present, inspect `upperdir` vs `lowerdir`, `merged`, `config.v2.json`, `hostname/hosts/resolv.conf`, logs, bind mounts, and Docker socket exposure. Recover deleted files from upper/lower layers and overlay whiteouts.
5. **Verify.** Reconstruct the final filesystem view in a safe sandbox (no privileged docker run), extract the flag/malware/config, and record image digest, layer digest/offset, whiteout evidence, and hashes. Note provenance and any malicious layer/entrypoint.

## Guardrails

Do not execute image entrypoints on the host. Inspect in a disposable sandbox with no network and no privileged mounts.

## Research basis

- Primary reference: https://docs.docker.com/reference/cli/docker/image/save/ and https://docs.docker.com/engine/storage/drivers/overlayfs-driver/
- Secondary reference: https://specs.opencontainers.org/image-spec/
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
import io, tarfile
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:256] if path.is_file() else b""
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "head_hex:", data[:16].hex())
if path.is_file():
    try:
        with tarfile.open(path, "r:*") as tar:
            names = tar.getnames()
            print("tar_members:", len(names), "manifest:", any(n.endswith("manifest.json") for n in names), "oci_index:", any(n == "index.json" for n in names), "whiteouts:", sum(1 for n in names if "/.wh." in n or n.startswith(".wh.")))
            print("sample_members:", names[:12])
    except Exception as exc:
        print("tar_probe:", type(exc).__name__, str(exc)[:120])
```

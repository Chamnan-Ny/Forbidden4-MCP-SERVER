# AI Risks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9DBBFE0D42E463DE`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-Risk-Frameworks.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Risk-Frameworks.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Owasp has identified the top 10 machine learning vulnerabilities that can affect AI systems. These vulnerabilities can lead to various security issues, including data poisoning, model inversion, and adversarial attacks. Understanding these vulnerabilities is crucial for building secure AI systems. For an updated and detailed list of the top 10 machine learning vulnerabilities, refer to the OWASP Top 10 Machine Learning Vulnerabilities project.[[1]](#references) Input Manipulation Attack: An attacker adds tiny, often invisible changes to incoming data so the model makes the wrong decision.\ Example*: A few specks of paint on a stop‑sign fool a self‑driving car into "seeing" a speed‑limit sign

## Concept

Owasp has identified the top 10 machine learning vulnerabilities that can affect AI systems. These vulnerabilities can lead to various security issues, including data poisoning, model inversion, and adversarial attacks. Understanding these vulnerabilities is crucial for building secure AI systems. For an updated and detailed list of the top 10 machine learning vulnerabilities, refer to the OWASP Top 10 Machine Learning Vulnerabilities project.[[1]](#references) Input Manipulation Attack: An attacker adds tiny, often invisible changes to incoming data so the model makes the wrong decision.\ Example*: A few specks of paint on a stop‑sign fool a self‑driving car into "seeing" a speed‑limit sign

## Objective

Reproduce the documented solution for AI Risks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Prompt leakage via debug and monitoring endpoints
- Rootless containers with no network and UNIX sockets
- GPU device-node minimization
- LSM confinement for inference workers

## Tools

strings, file

## Phases

### analysis: Prompt leakage via debug and monitoring endpoints

Treat the inference API as a multi-user sensitive service. Debug or monitoring routes can expose prompt contents, slot state, model metadata, or internal queue information. In llama.cpp, the /slots endpoint is especially sensitive because it exposes per-slot state and is only meant for slot inspection/management.[[8]](#references) For black-box fingerprinting and testing of exposed model runners and related AI services, check Exposed Self-Hosted AI Services. Put a reverse proxy in front of the i

```nginx
map "$request_method:$uri" $llm_whitelist {
    default 0;

    "GET:/health"              1;
    "GET:/v1/models"           1;
    "POST:/v1/completions"     1;
    "POST:/v1/chat/completions" 1;
}

server {
    listen 127.0.0.1:80;

    location / {
        if ($llm_whitelist = 0) { return 403; }
        proxy_pass http://unix:/run/llama-cpp/llama-cpp.sock:;
    }
}
```

### analysis: Rootless containers with no network and UNIX sockets

If the inference daemon supports listening on a UNIX socket, prefer that over TCP and run the container with no network stack:[[8]](#references) Benefits: network none removes inbound/outbound TCP/IP exposure and avoids user-mode helpers that rootless containers would otherwise need. A UNIX socket lets you use POSIX permissions/ACLs on the socket path as the first access-control layer. userns=keep-id and rootless Podman reduce the impact of a container breakout because container root is not host

```bash
podman run --rm -d \
  --network none \
  --user 1000:1000 \
  --userns=keep-id \
  --umask=007 \
  --volume /var/lib/models:/models:ro \
  --volume /srv/llm/socks:/run/llama-cpp \
  ghcr.io/ggml-org/llama.cpp:server-cuda13 \
    --host /run/llama-cpp/llama-cpp.sock \
    --model /models/model.gguf \
    --parallel 4 \
    --no-slots
```

### analysis: GPU device-node minimization

For GPU-backed inference, /dev/nvidia* files are high-value local attack surfaces because they expose large driver ioctl() handlers and potentially shared GPU memory-management paths.[[8]](#references) Do not leave /dev/nvidia* world writable. Restrict nvidia, nvidiactl, and nvidia-uvm with NVreg_DeviceFileUID/GID/Mode, udev rules, and ACLs so only the mapped container UID can open them. Blacklist unnecessary modules such as nvidia_drm, nvidia_modeset, and nvidia_peermem on headless inference ho

```bash
options nvidia NVreg_DeviceFileUID=0
options nvidia NVreg_DeviceFileGID=0
options nvidia NVreg_DeviceFileMode=0660
```

### analysis: LSM confinement for inference workers

AppArmor/SELinux/seccomp should be used as defense in depth around the inference process:[[8]](#references) Allow only the shared libraries, model paths, socket directory, and GPU device nodes that are actually required. Explicitly deny high-risk capabilities such as sys_admin, sys_module, sys_rawio, and sys_ptrace. Keep the model directory read-only and scope writable paths to the runtime socket/cache directories only. Monitor denial logs because they provide useful detection telemetry when the

**Expected:** deny capability sys_admin,
deny capability sys_module,
deny capability sys_rawio,
deny capability sys_ptrace,

/usr/lib/x86_64-linux-gnu/** mr,
/dev/nvidiactl rw,
/dev/nvidia0 rw,
/var/lib/models/** r,
owner /srv/llm/** rw,

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-Risk-Frameworks.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Risk-Frameworks.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

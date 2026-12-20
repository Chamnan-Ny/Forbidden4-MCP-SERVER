# TrustedHash Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7AD3343F49E3DE30`
> Repository: hax1ng/r3ctf-2026-writeups
> Original path: pwn/TrustedHash.md
> Source: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/pwn/TrustedHash.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Unknown
**Difficulty:** 

## Description

There are two sides: Our VM: we can SSH in as root and control userspace. The attester/checker: a remote service that periodically checks the VM, encrypts the flag to a key inside the VM's TPM flow, and asks the VM to hash it. The intended “secure” flow is: 1. The attester connects to trusted_hash_agent on the VM. 2. The agent forwards JSON requests to /dev/trusted_hash. 3. /dev/trusted_hash is handled by a signed kernel module. 4. The kernel module creates TPM-backed keys and returns attestation evidence. 5. The attester verifies PCR values, EK cert, AK/decrypt key, and a module-signer signature. 6. If everything looks good, the attester encrypts the flag to the returned decrypt key. 7. The

## Concept

There are two sides: Our VM: we can SSH in as root and control userspace. The attester/checker: a remote service that periodically checks the VM, encrypts the flag to a key inside the VM's TPM flow, and asks the VM to hash it. The intended “secure” flow is: 1. The attester connects to trusted_hash_agent on the VM. 2. The agent forwards JSON requests to /dev/trusted_hash. 3. /dev/trusted_hash is handled by a signed kernel module. 4. The kernel module creates TPM-backed keys and returns attestation evidence. 5. The attester verifies PCR values, EK cert, AK/decrypt key, and a module-signer signature. 6. If everything looks good, the attester encrypts the flag to the returned decrypt key. 7. The

## Objective

Reproduce the documented solution for TrustedHash Writeup and recover the flag.

## Prerequisites

- There are two sides: Our VM: we can SSH in as root and control userspace. The attester/checker: a remote service that periodically checks the VM, encrypts the flag to a key inside the VM's TPM flow, and asks the VM to hash it. The intended “secure” flow is: 1. The attester connects to trusted_hash_agent on the VM. 2. The agent forwards JSON requests to /dev/trusted_hash. 3. /dev/trusted_hash is ha

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The setup, in normal words
- First idea: hook the decrypt function
- The actual leak: hash state, not TPM state
- Why BPF worked here

## Phases

### analysis: The setup, in normal words

There are two sides: Our VM: we can SSH in as root and control userspace. The attester/checker: a remote service that periodically checks the VM, encrypts the flag to a key inside the VM's TPM flow, and asks the VM to hash it. The intended “secure” flow is: 1. The attester connects to trusted_hash_agent on the VM. 2. The agent forwards JSON requests to /dev/trusted_hash. 3. /dev/trusted_hash is handled by a signed kernel module. 4. The kernel module creates TPM-backed keys and returns attestatio

**Expected:** trusted_hash_result=5489e9e805c0b14357fc9a6a8b8af966e67b1b1586208e89008a33934bc0d9ed

### exploitation: First idea: hook the decrypt function

Looking at the source, the juicy function is in the kernel module: Locally, I made a tiny kernel module with a kretprobe on tpm2_rsa_decrypt. It grabbed the plaintext pointer and dumped it through /proc. That worked in the dev environment. But remotely this fails because the production VM is in kernel lockdown mode: So we cannot just load our own kernel module.

```c
rc = tpm2_rsa_decrypt(..., plaintext, ..., &plaintext_size);
sha256_update(&hash_ctx, plaintext, plaintext_size);
sha256_final(&hash_ctx, req->result);
```

**Expected:** Lockdown: unsigned module loading is restricted

### analysis: The actual leak: hash state, not TPM state

The important observation was: the flag does not only exist in the TPM decrypt output buffer. Before returning the hash, the kernel module feeds the plaintext into Linux's SHA-256 code: For small inputs, SHA-256 stores the pending bytes inside its context buffer before finalizing. The flag is short, so right before sha256_final() runs, hash_ctx still contains the original flag bytes in its internal 64-byte block buffer. In other words, even though the module later wipes plaintext, the flag has a

```c
struct sha256_ctx hash_ctx;

sha256_init(&hash_ctx);
sha256_update(&hash_ctx, plaintext, plaintext_size);
sha256_final(&hash_ctx, req->result);
```

**Expected:** output buffer.

### analysis: Why BPF worked here

Regular BPF memory reads were blocked, but BPF fentry has typed access to function arguments using kernel BTF info. /sys/kernel/btf/vmlinux exposed BTF metadata. From that, I found the BTF id for sha256_final: Then I attached a BPF fentry program to sha256_final. Its argument is: The BPF program copies the sha256_ctx structure into a BPF map. It does not use bpf_probe_read_kernel, so lockdown did not reject it. The relevant idea is basically: I implemented this manually with raw bpf() syscalls b

```c
void sha256_final(struct sha256_ctx *sctx, u8 *out)
```

**Expected:** sha256_final -> BTF id 152045

### analysis: Why BPF worked here (command 2)

Regular BPF memory reads were blocked, but BPF fentry has typed access to function arguments using kernel BTF info. /sys/kernel/btf/vmlinux exposed BTF metadata. From that, I found the BTF id for sha256_final: Then I attached a BPF fentry program to sha256_final. Its argument is: The BPF program copies the sha256_ctx structure into a BPF map. It does not use bpf_probe_read_kernel, so lockdown did not reject it. The relevant idea is basically: I implemented this manually with raw bpf() syscalls b

```c
SEC("fentry/sha256_final")
int BPF_PROG(capture, struct sha256_ctx *ctx, u8 *out) {
    saved_ctx = *ctx;
    return 0;
}
```

**Expected:** sha256_final -> BTF id 152045

### analysis: Result

Once the fentry probe was attached, I waited for the periodic attester run. The first captured SHA-256 context was unrelated attestation data, but the next one was clearly the flag sitting in the SHA-256 buffer: So the flag was:

**Expected:** count=56
buf_hex=72336374667b5448335f56337269663145722d6f774e732d7468455f54727553542d4255745f594f755f4f776e5f5468652d72346d37397d0000000000000000
ascii=<REDACTED_FLAG>........
...
<REDACTED_FLAG>

## Source

- Repository: `hax1ng/r3ctf-2026-writeups`
- Path: `pwn/TrustedHash.md`
- Commit: `9fba9f3c4edbdf007c3b05ae0144795728fbf69e`
- URL: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/pwn/TrustedHash.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

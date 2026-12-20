# ghostwatch.bpf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E72B710F63030F5E`
> Repository: acisoru/GoCTF2026-TaskBased
> Original path: forensic/hard/src/challenge/ebpf/ghostwatch.bpf.c
> Source: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/forensic/hard/src/challenge/ebpf/ghostwatch.bpf.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** GoCTF 2026 TaskBased
**Difficulty:** 

## Description

include "vmlinux.h" include  include  include  include "flag_blob.h"

## Concept

include "vmlinux.h" include  include  include  include "flag_blob.h"

## Objective

Use the documented ghostwatch.bpf script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- ghostwatch.bpf
- forensics

## Phases

### analysis: Review the documented script

include "vmlinux.h" include  include  include  include "flag_blob.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: ghostwatch.bpf

Run the documented ghostwatch.bpf script with challenge-specific values.

```c
#include "vmlinux.h"

#include 
#include 
#include 

#include "flag_blob.h"

char LICENSE[] SEC("license") = "GPL";

struct ghostwatch_event {
    __u32 pid;
    __u32 tgid;
    __u32 event_type;
    char comm[16];
    char path[64];
};

enum ghostwatch_event_type {
    EVENT_EXEC = 1,
    EVENT_TRIGGER = 2,
};

struct {
    __uint(type, BPF_MAP_TYPE_RINGBUF);
    __uint(max_entries, 1 pid = (__u32)bpf_get_current_pid_tgid();
    event->tgid = (__u32)(bpf_get_current_pid_tgid() >> 32);
    event->event_type = event_type;
    bpf_get_current_comm(event->comm, sizeof(event->comm));

    if (path) {
        __builtin_memcpy(event->path, path, sizeof(event->path));
    } else {
        event->path[0] = '\0';
    }

    bpf_ringbuf_submit(event, 0);
}

static __always_inline void reveal_flag(void)
{
    __u32 zero = 0;
    __u32 one = 1;
    __u32 *state = bpf_map_lookup_elem(&armed, &zero);

    if (state && *state == 1) {
        return;
    }

    GHOSTWATCH_UPDATE_FLAG_CHUNKS(flag_chunks);
    bpf_map_update_elem(&armed, &zero, &one, BPF_ANY);
}

SEC("tracepoint/syscalls/sys_enter_execve")
int handle_exec(struct trace_event_raw_sys_enter *ctx)
{
    const char *filename = (const char *)ctx->args[0];
    char path[64] = {};

    if (!has_target_comm()) {
        return 0;
    }

    if (!copy_user_string(path, sizeof(path), filename)) {
        return 0;
    }

    emit_event(EVENT_EXEC, path);
    return 0;
}

SEC("tracepoint/syscalls/sys_enter_openat")
int handle_openat(struct trace_event_raw_sys_enter *ctx)
{
    const char *filename = (const char *)ctx->args[1];
    char path[64] = {};

    if (!has_target_comm()) {
        return 0;
    }

    if (!copy_user_string(path, sizeof(path), filename)) {
        return 0;
    }

    if (__builtin_memcmp(path, GHOSTWATCH_TRIGGER_PATH, sizeof(GHOSTWATCH_TRIGGER_PATH)) == 0) {
        reveal_flag();
        emit_event(EVENT_TRIGGER, path);
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/GoCTF2026-TaskBased`
- Path: `forensic/hard/src/challenge/ebpf/ghostwatch.bpf.c`
- Commit: `c9086f7e926761c9576436b6ec667acb38d60515`
- URL: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/forensic/hard/src/challenge/ebpf/ghostwatch.bpf.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

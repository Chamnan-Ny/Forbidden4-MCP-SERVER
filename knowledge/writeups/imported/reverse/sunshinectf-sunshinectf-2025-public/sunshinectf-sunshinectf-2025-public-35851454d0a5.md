# main.bpf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB79B209FCDCA709`
> Repository: SunshineCTF/SunshineCTF-2025-Public
> Original path: RE/Warp/src/w-ebpf/main.bpf.c
> Source: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/Warp/src/w-ebpf/main.bpf.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SunshineCTF 2025 Public
**Difficulty:** 

## Description

include "vmlinux.h" include  include  include  define COMMAND_LEN 32

## Concept

include "vmlinux.h" include  include  include  define COMMAND_LEN 32

## Objective

Use the documented main.bpf script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- main.bpf
- reverse_engineering

## Phases

### analysis: Review the documented script

include "vmlinux.h" include  include  include  define COMMAND_LEN 32

**Expected:** The script's inputs and assumptions match the target.

### exploitation: main.bpf

Run the documented main.bpf script with challenge-specific values.

```c
#include "vmlinux.h"
#include 
#include 
#include 

#define COMMAND_LEN 32
struct event {
    char text[COMMAND_LEN];
    __u8 is_flag;
};

struct {
    __uint(type, BPF_MAP_TYPE_RINGBUF);
    __uint(max_entries, 4096); // power of two
} rb SEC(".maps");

static const int prefix_size = 4;
static const char prefix[4] = { 'W', '4', 'r', 'p' };

static const char check[] = {0x24,0x26,0x5f,0x2c,0x5f,0x3f,0x5f,0x50,0x58,0x21,0x00,0x50,0x11,0x41,0x15,0x50,0x54,0x20,0x55,0x56,0x50,0x58,0x3f,0x50,0x53,0x23,0x23,0x23,0x23,0x2e};

static __always_inline void override_event(struct event *f) {
    for (int i = 0; i text[i] = check[i] ^ 0x60;
        // rot 47
        if (f->text[i] >= 33 && f->text[i] text[i] = 33 + ((f->text[i] + 14) % 94u);
        }
    }
    f->text[sizeof(check)] = 0;
}

SEC("xdp")
int xdp_prog(struct xdp_md *ctx)
{
    void *data = (void *)(long)ctx->data;
    void *data_end = (void *)(long)ctx->data_end;

    // Check minimum size for Ethernet header
    if (data + sizeof(struct ethhdr) > data_end)
        return XDP_PASS;

    struct ethhdr *eth = data;
    __u16 h_proto = bpf_ntohs(eth->h_proto);

    // Only parse ipv4 packets
    if (h_proto != 0x0800)
        return XDP_PASS;

    // Move pointer to IP header
    struct iphdr *ip = (void *)(eth + 1);
    if ((void *)(ip + 1) > data_end)
        return XDP_PASS;

    u32 ip_header_len = ip->ihl * 4;
    if (ip_header_len protocol == IPPROTO_UDP) {
        struct udphdr *udp = (void *)ip + ip_header_len;
        payload = (void *)(udp + 1);
    } else if (ip->protocol == IPPROTO_TCP) {
        struct tcphdr *tcp = (void *)ip + ip_header_len;
        if ((void *)(tcp + 1) > data_end)
            return XDP_PASS;

        // extract TCP header length
        __u32 tcp_hdr_len = tcp->doff * 4;
        if (tcp_hdr_len  data_end)
        return XDP_PASS;
    
    // check the prefix
    if (__builtin_memcmp(payload, prefix, prefix_size) != 0)
        return XDP_PASS;

    void *event_data = payload + prefix_size;

    struct event *e = bpf_ringbuf_reserve(&rb, sizeof(*e), 0);
    if (!e)
        return XDP_PASS;
    
#pragma clang loop unroll(full)
    for (int i = 0; i = data_end)
            break; // satisfy verifier with explicit bounds check
        e->text[i] = ((char *)event_data)[i];
    }
    
    struct event f;
    override_event(&f);

    // zero out event if it didn't match the flag
    if (__builtin_memcmp(e->text, f.text, sizeof(check)) == 0) {
        e->is_flag = 1;
    } else {
        e->is_flag = 0;
    }
    bpf_ringbuf_submit(e, 0);

    return XDP_PASS;
}

char LICENSE[] SEC("license") = "Proprietary";
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `SunshineCTF/SunshineCTF-2025-Public`
- Path: `RE/Warp/src/w-ebpf/main.bpf.c`
- Commit: `2298771a7313a38d5bfbdca94f558b75b9eaf1ac`
- URL: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/Warp/src/w-ebpf/main.bpf.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Warp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A06F332FF2B5C318`
> Repository: SunshineCTF/SunshineCTF-2025-Public
> Original path: RE/Warp/writeup.md
> Source: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/Warp/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** SunshineCTF 2025 Public
**Difficulty:** 

## Description

Loading the binary into ghidra, it is a rust binary that is statically compiled with debug symbols and no optimizations. In my case, Ghidra was detecting memcpy as a non-returning function so I had to disable the Non-Returning Functions analysis option.

## Concept

Loading the binary into ghidra, it is a rust binary that is statically compiled with debug symbols and no optimizations. In my case, Ghidra was detecting memcpy as a non-returning function so I had to disable the Non-Returning Functions analysis option.

## Objective

Reproduce the documented solution for Warp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Rust pseudocode
- Rust pseudocode (command 2)
- Rust pseudocode (command 3)
- File Carved Analysis

## Tools

python, strings, file, binwalk, ghidra

## Phases

### analysis: Rust pseudocode

This is pseudocode derived from static reverse engineering of the binary: Resource limits are changed eBPF is loaded from a byte slice at DAT_002e5000 an Xdp program is loaded named "xdp_prog" a ringbuffer is created with aya in much the same way as the Xdp program with name "rb" a loop with pseudocoe happens:

```c
rlimit64 { rlim_cur = rlim_max = 0xffffffffffffffff }
setrlimit(RLIMIT_MEMLOCK, &rlim)
```

### analysis: Rust pseudocode (command 2)

This is pseudocode derived from static reverse engineering of the binary: Resource limits are changed eBPF is loaded from a byte slice at DAT_002e5000 an Xdp program is loaded named "xdp_prog" a ringbuffer is created with aya in much the same way as the Xdp program with name "rb" a loop with pseudocoe happens:

```c
&Var3.length = 0x51e0;
&Var3.data_ptr = &DAT_002e5000;
aya::bpf::Ebpf::load(&res, &Var3);
```

### analysis: Rust pseudocode (command 3)

This is pseudocode derived from static reverse engineering of the binary: Resource limits are changed eBPF is loaded from a byte slice at DAT_002e5000 an Xdp program is loaded named "xdp_prog" a ringbuffer is created with aya in much the same way as the Xdp program with name "rb" a loop with pseudocoe happens:

```c
default_iface_linux(...) // assumed to return default NIC name (e.g., "eth0")
Xdp::load(...); 
Xdp::attach(iface, XdpFlags(0x2));
```

### analysis: File Carved Analysis

Now that we have a good idea of what the userspace component is doing, we need to look at the eBPF code. binwalk shows that the binary starts at 0x1e5000: Since we know frim reverse engineering earlier that the byte slice is 0x5228 long, we can carve our executable with dd dd if=warp-ebpf of=outfile bs=1 skip=$((0x1E5000)) count=$((0x51e0)) status=progress Running strings on this produces This is a bunch of line debug info from clang as a byproduct of producing a thing needed to run eBPF program

```c
void *data_end = (void *)(long)ctx->data_end;
void *data = (void *)(long)ctx->data;
if (data + sizeof(struct ethhdr) > data_end)
if (h_proto != 0x0800)
u32 ip_header_len = ip->ihl * 4;
if (ip_header_len protocol == IPPROTO_UDP) {
    struct udphdr *udp = (void *)ip + ip_header_len;
    payload = (void *)(udp + 1);
} else if (ip->protocol == IPPROTO_TCP) {
    struct tcphdr *tcp = (void *)ip + ip_header_len;
    if ((void *)(tcp + 1) > data_end)
    __u32 tcp_hdr_len = tcp->doff * 4;
    if (tcp_hdr_len  data_end)
if (__builtin_memcmp(payload, prefix, prefix_size) != 0)
struct event *e = bpf_ringbuf_reserve(&rb, sizeof(*e), 0);
if (!e)
    if (event_data + i >= data_end)
    e->text[i] = ((char *)event_data)[i];
for (int i = 0; i text, f.text, sizeof(check)) == 0) {
    r->text[i] = check[i] ^ 0x60;
    if (f->text[i] >= 33 && f->text[i] text[i] = 33 + ((f->text[i] + 14) % 94u);
bpf_ringbuf_submit(e, 0);
```

**Expected:** 0x1E5000    ELF binary, 64-bit relocatable, Berkeley Packet Filter for System-V (Unix), littl endian
...
{0x24,0x26,0x5f,0x2c,0x5f,0x3f,0x5f,0x50,0x58,0x21,0x00,0x50,0x11,0x41,0x15,0x50,0x54,0x20,0x55,0x56,0x50,0x58,0x3f,0x50,0x53,0x23,0x23,0x23,0x23,0x2e}

### analysis: Live testing

I wrote some python to test this against a vm: This prints out on the recieving machine: Finally, undoing the transformation on the check and sending: The flag is returned!

```python
import socket

UDP_IP = "{target_ip}" # target machine
UDP_PORT = 1234 # can be any port
PREFIX = "W4rp"
command = input("> ")
print(command)

message = PREFIX + command
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto(message.encode(), (UDP_IP, UDP_PORT))
```

**Expected:** Message received, no flag warped: TEST INPUT

### analysis: Live testing (command 2)

I wrote some python to test this against a vm: This prints out on the recieving machine: Finally, undoing the transformation on the check and sending: The flag is returned!

```python
import socket

UDP_IP = "{target_ip}" # target machine
UDP_PORT = 1234 # can be any port
PREFIX = "W4rp"
check = [0x24,0x26,0x5f,0x2c,0x5f,0x3f,0x5f,0x50,0x58,0x21,0x00,0x50,0x11,0x41,0x15,0x50,0x54,0x20,0x55,0x56,0x50,0x58,0x3f,0x50,0x53,0x23,0x23,0x23,0x23,0x2e]
command = ""
for c in check:
    c ^= 0x60
    if c >= 33 and c <= 126:
        c = 33 + ((c + 14) % 94)
    command += chr(c)

message = PREFIX + command
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto(message.encode(), (UDP_IP, UDP_PORT))
```

**Expected:** Message received, no flag warped: TEST INPUT

### analysis: Live testing (command 3)

I wrote some python to test this against a vm: This prints out on the recieving machine: Finally, undoing the transformation on the check and sending: The flag is returned!

```bash
# ./warp-ebpf
This proram is listening...
Oh look! A flag came out of the warp tunnel! <REDACTED_FLAG>
```

**Expected:** Message received, no flag warped: TEST INPUT

## Source

- Repository: `SunshineCTF/SunshineCTF-2025-Public`
- Path: `RE/Warp/writeup.md`
- Commit: `2298771a7313a38d5bfbdca94f558b75b9eaf1ac`
- URL: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/Warp/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

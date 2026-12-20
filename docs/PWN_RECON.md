# Pwn recon pipeline

These tools close the loop between a menu-driven heap binary, an unknown remote
libc, and a seccomp-filtered `open/read/write` chain. They are stateful and work
with `pwn_open` sessions; the Docker solver remains the place for disposable
scripts.

## 1. Plan the challenge

```text
pwn_plan(challenge_id)
```

Runs pwn triage (protections, menu strings, free/UAF hints), decodes the
seccomp filter, and retrieves playbooks with several pwn-specific queries. The
result includes a `pipeline` and the top playbooks with hit counts. Use it
before choosing a primitive; it is designed to surface the unknown-libc,
heap-UAF, and ORW techniques that generic search often ranks below imported
write-ups.

## 2. Decode seccomp

```text
pwn_seccomp(challenge_id)                 # runs seccomp-tools dump
pwn_seccomp(bpf_hex="20 00 00 00 04 ...")
pwn_seccomp(seccomp_tools_output="...")
```

Returns `allowed_names`, `default_action`, and `strategy`. A typical result:

```json
{
  "default_action": "KILL_PROCESS",
  "allowed_names": ["read", "write", "open", "openat", "rt_sigreturn", "..."],
  "strategy": [
    "Direct ORW is allowed: open/openat -> read -> write.",
    "rt_sigreturn is allowed: SROP is viable if gadgets are scarce.",
    "execve/execveat are denied: do not plan on a shell; exfiltrate the file."
  ]
}
```

When `seccomp-tools` is not installed, the tool scans the binary's `.rodata`
for a BPF program and interprets it.

## 3. Simulate the heap sequence

```text
pwn_heap_sim(ops=[
  {"op":"malloc","size":0x20,"id":"A.obj"},
  {"op":"malloc","size":0x1000,"id":"C0"},
  {"op":"malloc","size":0x20,"id":"R0"},
  {"op":"free","id":"C0"},
  {"op":"malloc","size":0x20,"id":"B.data"},
  {"op":"malloc","size":0x20,"id":"R1"}
])
```

The model covers tcache (7 entries per bin), fastbins, unsorted splitting,
small-bin exact fits, top consolidation, and merge warnings. It returns chunk
addresses, bins, a trace, and `adjacent` user-address deltas. Use it to confirm
where a victim object lands before running the menu. The model is a planning
aid, not a bit-exact glibc implementation; verify surprising layouts with
`pwn_heap_replay` or gdb.

## 3b. Replay the real allocations

```text
pwn_heap_replay(challenge_id, input_hex="...", timeout=60)
pwn_heap_replay(challenge_id, exploit_code="<python using CTF_BINARY>")
```

The solver compiles an `LD_PRELOAD` logger and runs the challenge (or the
supplied exploit) with only the target process logging. It returns the real
`malloc/free/calloc/realloc` sequence, live chunks with request/chunk sizes, and
adjacent user-address deltas. The logger filters by process name
(`CTF_HEAP_TARGET`), so Python, gcc, the shell, and `cat` do not pollute the
log. Use it to confirm a simulator prediction such as the victim object at
`U+0x30`.

Both local-run tools default `auto_libc=True`. If the solver image's glibc is
older than the challenge requires (for example the image has 2.36 and the
binary needs `GLIBC_2.38`), they mount the host `/lib/x86_64-linux-gnu` at
`/libc` and run through its loader. Pass `libc_dir` to use a specific
libc/loader pair instead, or `auto_libc=False` to force the image libc.

## 4. Resolve the real remote libc

`pwn_libc_profile(session_id, leak, read_code)` takes a leak and a read
callback defined in `pwn_py`'s namespace:

```python
def read(addr, n):
    # Use the exploit's arbitrary-read primitive here.
    s.send(b"READ " + hex(addr).encode() + b" " + str(n).encode() + b"\n")
    s.recv_until(b"> ")
    return s.recv_exact(n)
```

The tool:

1. Checks the cross-challenge cache (`guess_profiles`) using the leak low 12
   bits and verifies a candidate base with an ELF-magic read.
2. Otherwise binary-searches the mapping containing the leak, parses the
   in-memory ELF/dynsym, and resolves `environ`, `system`, `_IO_2_1_stdout_`,
   `_IO_wfile_jumps`, etc.
3. Dumps the PT_LOAD image, scans executable segments for gadgets, and finds
   `call *-0x88(%rbp)` to report `main_return_candidates`.
4. Saves the profile by build id under
   `~/.local/share/ctf-hunter-mcp/libc_profiles/`.

Returned symbol values are normalized offsets. `delta` is `leak - base`, so the
same leak type can be reused later. The profile carries `gadget_table` (all
occurrences) and `gadgets` (one summary per name).

`pwn_libc_cache(leak="0x7f...")` returns `candidate_base` values for cached
profiles whose known delta matches the leak low 12 bits. Always verify with an
ELF-magic read; the low bits alone are not proof.

`pwn_gadgets(profile_key=..., needs=["pop rdi","syscall"])` filters the profile,
and `pwn_gadgets(libc_path=..., memory_image=True)` scans a raw memory dump.

## 5. Build the ORW chain

```text
pwn_orw_chain(profile_key="9851d79b...", paths=["flag","/flag","flag.txt"],
              chain_addr="0x7ffffff00000")
```

The builder selects the best available gadgets:

| Register | Preference order |
|---|---|
| `rdi` | `pop rdi; ret` |
| `rsi` | `pop rsi; ret`, `pop rsi; pop r15; ret`, `pop rsi; pop rbp; ret`, ... |
| `rdx` | `pop rdx; ret`, multi-pop variants, or `pop rax; <value>; xchg rdx, rax; ret` |
| `rax` | `pop rax; ret` |
| syscall | `syscall; ret` (nop-padded variants included) |

It returns `chain` with per-qword notes, `blob_hex`, `layout` (path/buffer
addresses), and the chosen gadgets. Paths and the read buffer are appended
after the chain; `data_addr` places them at a separate writable address. If core
gadgets are missing, the result says exactly which ones and suggests SROP.

## 6. Triage the crash

```text
pwn_crash_triage(challenge_id, exploit_code="<python using CTF_BINARY>")
pwn_crash_triage(challenge_id, input_hex="...")
```

The solver compiles a small `LD_PRELOAD` handler that catches
SIGSEGV/SIGABRT/SIGILL/SIGSYS and writes registers to `/work/crash.txt`. The
tool parses it and diagnoses:

- RIP below the usual mapping range → a raw gadget/libc offset is missing its
  base (for example `0xe5b07` instead of `libc+0xe5b07`);
- SIGSYS → a disallowed syscall reached the seccomp filter;
- SIGABRT → glibc heap corruption / double free / fortify;
- a non-zero fault address with a high RIP → a data access, not a control-flow
  hijack; inspect RAX/RDI/RSI/RDX.

`exploit_code` receives `CTF_BINARY`, `CTF_INPUT`, `CTF_LIBC_DIR`,
`CTF_LIBC_LD`, and `CTF_LOADER`. Pass `libc_dir` to mount a specific
libc/loader pair at `/libc`.

## 7. Record artifact recovery

```text
record_artifact_recovery(challenge_id, candidate="PREFIX{...}",
                         session_id="ps_...", technique="orw_read",
                         evidence="open('flag')/read/write chain output")
```

This stores a `strong_candidate` with a transcript hash and a verification
record. It deliberately does not mark the flag platform-verified. Use
`verify_flag` / `submit_flag_ctfd` for official acceptance.

## Cache layout

```text
~/.local/share/ctf-hunter-mcp/libc_profiles/
  index.json
  <build-id>/profile.json
  <build-id>/libc.bin
```

`index.json` stores build id, version, delta, leak low 12 bits, base, symbol
count, gadget count, and timestamp. Delete an entry to force a fresh dump.

## Known limits

- The heap simulator is an approximate teaching model; tcache counts and
  fastbin consolidation are simplified. Validate destructive steps locally.
- `pwn_libc_profile` reads the mapped PT_LOADs over the live primitive. With a
  slow menu protocol, use large read chunks and keep an eye on the service's
  alarm; the tool reads 256 KiB per round trip by default.
- `pwn_crash_triage` needs `gcc` in the solver image. The image already has it;
  if a custom image does not, the tool returns the compiler error.
- `pwn_orw_chain` assumes `open`/`read`/`write` are allowed. Run
  `pwn_seccomp` first when the filter is unknown.

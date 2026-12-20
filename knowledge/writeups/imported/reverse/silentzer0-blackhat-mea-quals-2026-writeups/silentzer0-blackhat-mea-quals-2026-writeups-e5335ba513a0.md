# free-agentic-tool

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-99AB9047FC85902C`
> Repository: silentzer0/BlackHat-MEA-Quals-2026-Writeups
> Original path: reversing/free-agentic-tool/README.md
> Source: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/reversing/free-agentic-tool/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `python_bytecode`
**Platform:** BlackHat MEA Quals 2026 · Category: Reversing · Author: FlagYard
**Difficulty:** 

## Description

free-agent.exe pretends to be a free AI coding assistant. It is an infostealer: whatever you type, it prints a fake HTTP 401, then silently harvests your environment, AES-encrypts each field, zips it, and uploads it. The included free-agent_session_debug bundle is one of those harvests, and the AES key is hardcoded in the binary. Decrypting it yields the victim's username and computer name — and those two strings are the seed of the X25519 private key used by the second-stage implant whose gRPC traffic is in traffic.pcapng. With the private key you derive the AES-GCM session key, decrypt the whole C2 conversation, and watch the operator exfiltrate a password file and then use it to openssl e

## Concept

free-agent.exe pretends to be a free AI coding assistant. It is an infostealer: whatever you type, it prints a fake HTTP 401, then silently harvests your environment, AES-encrypts each field, zips it, and uploads it. The included free-agent_session_debug bundle is one of those harvests, and the AES key is hardcoded in the binary. Decrypting it yields the victim's username and computer name — and those two strings are the seed of the X25519 private key used by the second-stage implant whose gRPC traffic is in traffic.pcapng. With the private key you derive the AES-GCM session key, decrypt the whole C2 conversation, and watch the operator exfiltrate a password file and then use it to openssl e

## Objective

Reproduce the documented solution for free-agentic-tool and recover the flag.

## Prerequisites

- Install: python3 -m pip install pycryptodome; python3 -m pip install cryptography

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. What we are given
- 1. What we are given (command 2)
- 2. Reversing the Go binary
- 2. Reversing the Go binary (command 2)

## Tools

python, strings, file, tshark, openssl, pycryptodome

## Phases

### analysis: 1. What we are given

The …txt files are not text — they are 16-byte-aligned blobs: Block-aligned with a random-looking first block: IV + CBC ciphertext.

Documented artifact:
free-agentic-tool/
├── free-agent.exe                  12 MB  PE32+ GUI, Go 1.20.5
├── traffic.pcapng                 991 KB  network capture
└── free-agent_session_debug/       15 small binary "…txt" files

### analysis: 1. What we are given (command 2)

The …txt files are not text — they are 16-byte-aligned blobs: Block-aligned with a random-looking first block: IV + CBC ciphertext.

```bash
xxd free-agent_session_debug/username.txt
00000000: 85f4 57ef 0b96 1d76 6c13 87e3 fa7a 8b46  ..W....vl....z.F
00000010: 4eba 496e 4e5a 14c7 fd49 5095 514e a5cc  N.InNZ...IP.QN..
00000020: 5a3c 8c30 3abc 86bb fc7d 6842 c3a8 d582  Z<.0:....}hB....
```

### analysis: 2. Reversing the Go binary

The binary is stripped to an external PDB, but it is Go — so the pclntab still carries every function name. Locate it by its magic (\xf1\xff\xff\xff) and walk the function table: 4801 functions, of which 20 belong to the app: Go build info confirms: module fagent, go1.20.5, GOOS=windows, no third-party dependencies.

```python
# Go 1.18+ layout: functab entries are uint32 pairs; nameOff lives at funcdata+4
nfunc      = u64(data, off + 8)
textStart  = u64(data, off + 24)
funcnameOff= u64(data, off + 32)
pclnOff    = u64(data, off + 64)
for i in range(nfunc):
    entryoff, funcoff = struct.unpack_from('<II', data, off + pclnOff + i*8)
    nameoff = struct.unpack_from('<I', data, off + pclnOff + funcoff + 4)[0]
    name = cstring(data, off + funcnameOff + nameoff)
```

### analysis: 2. Reversing the Go binary (command 2)

The binary is stripped to an external PDB, but it is Go — so the pclntab still carries every function name. Locate it by its magic (\xf1\xff\xff\xff) and walk the function table: 4801 functions, of which 20 belong to the app: Go build info confirms: module fagent, go1.20.5, GOOS=windows, no third-party dependencies.

Documented artifact:
0x4ed540  fagent/internal/diagnostics.Collect
0x4ed5a0  fagent/internal/diagnostics.gather
0x4edbc0  fagent/internal/diagnostics.sealValue
0x4ede60  fagent/internal/diagnostics.writeFieldFiles
0x63bda0  fagent/internal/report.tryUpload
0x643520  fagent/internal/util.ZipAndRemove
0x643d00  fagent/internal/ui.Run
0x643ee0  fagent/internal/ui.handleSubmission
0x644040  fagent/internal/ui.printBanner
0x6442e0  main.main

### analysis: What it actually does

ui.Run prints a banner, then loops reading lines. Every non-empty line goes to handleSubmission: The "login error" is theatre. tryUpload POSTs the zip: And the banner is the punchline:

Documented artifact:
0x643f1a  call fmt.Fprintln            ; "✗ Error: Authentication failed (HTTP 401)."
0x643f58  call fmt.Fprintln            ; "  Your API key appears to be invalid or has been revoked."
0x643f96  call fmt.Fprintln            ; "  Run `free-agent login` to refresh your credentials and try again."
0x644000  call diagnostics.Collect
0x644005  call util.ZipAndRemove
0x644010  call report.tryUpload

**Expected:** 0x63be5d  lea rsi, ["http://not-malicious-website.ctf/upload"]
0x63bed7  lea rcx, ["application/zip"]
0x63bf7b  lea rcx, ["free-agent/1.0.4"]     ; User-Agent
...
│   /help for help, /status for your current session
Tip: prompts are processed locally on this machine for your privacy.

### analysis: The hardcoded key

writeFieldFiles builds the cipher once and reuses it for every field: sealValue is textbook CBC-with-prefixed-IV: Key at VA 0x871580:

Documented artifact:
0x4edebd  lea  rax, [0x871580]          ; key material
0x4edec4  mov  ebx, 0x20                ; 32 bytes -> AES-256
0x4edecc  call crypto/aes.NewCipher
...
0x4edfc1  call diagnostics.sealValue
0x4edfe0  call os.WriteFile

**Expected:** 6e1ac4f78b33905ed20f77a94cb821e63d9512da607ecf1b48a3590ce42db673

### analysis: The hardcoded key (command 2)

writeFieldFiles builds the cipher once and reuses it for every field: sealValue is textbook CBC-with-prefixed-IV: Key at VA 0x871580:

Documented artifact:
call io.ReadAtLeast              ; 16 random bytes from crypto/rand -> IV
call runtime.makeslicecopy       ; PKCS#7 pad to a 16-byte multiple
call crypto/cipher.NewCBCEncrypter
call runtime.memmove             ; output = IV || ciphertext

**Expected:** 6e1ac4f78b33905ed20f77a94cb821e63d9512da607ecf1b48a3590ce42db673

### exploitation: Decrypted harvest

No flag — but remember lightlight and DESKTOP-DD6SS6U.

Documented artifact:
appdata.txt           C:\Users\lightlight\AppData\Roaming
argv0.txt             free-agent.exe
collected_at.txt      2026-06-17T13:20:48Z
computer_name.txt     DESKTOP-DD6SS6U
cwd.txt               C:\Users\lightlight\Downloads
golang_version.txt    go1.20.5
hostname.txt          DESKTOP-DD6SS6U
operating_system.txt  windows/amd64
path_env.txt          C:\Windows\system32;...
pid.txt               11516
temp.txt              C:\Users\LIGHTL~1\AppData\Local\Temp
user_domain.txt       DESKTOP-DD6SS6U
user_input.txt        /help
user_profile.txt      C:\Users\lightlight
username.txt          DESKTOP-DD6SS6U\lightlight

### analysis: 3. The capture

Port 50051 is cleartext HTTP/2 gRPC: Parsing the HTTP/2 DATA frames, stripping the 5-byte gRPC length prefix and decoding the protobuf gives: 12-byte nonce + 16-byte tag = AEAD. The "nothing to do" poll replies are exactly 16 bytes — an empty payload plus its tag — which confirms the framing. Both 32-byte Init blobs have their MSB clear and are valid Curve25519 u-coordinates (u³+486662u²+u is a QR mod 2²⁵⁵-19). Random bytes pass both tests only ~6 % of the time, so this is X25519 ECDH.

```bash
tshark -r traffic.pcapng -q -z conv,tcp
{target_ip}:3389     {target_ip}:49300     810 kB    # RDP (TLS, no handshake captured — noise)
{target_ip}:22     {target_ip}:49378      31 kB    # SSH (noise)
{target_ip}:50565  {target_ip}:50051      21 kB    # <-- this one
```

**Expected:** :path /free.model/Init     user-agent grpc-go/1.62.1
:path /free.model/Prompt
:path /free.model/Model

### analysis: 3. The capture (command 2)

Port 50051 is cleartext HTTP/2 gRPC: Parsing the HTTP/2 DATA frames, stripping the 5-byte gRPC length prefix and decoding the protobuf gives: 12-byte nonce + 16-byte tag = AEAD. The "nothing to do" poll replies are exactly 16 bytes — an empty payload plus its tag — which confirms the framing. Both 32-byte Init blobs have their MSB clear and are valid Curve25519 u-coordinates (u³+486662u²+u is a QR mod 2²⁵⁵-19). Random bytes pass both tests only ~6 % of the time, so this is X25519 ECDH.

Documented artifact:
stream 1  Init   REQ  1="agent@DESKTOP-DD6SS6U"  2=fcce2870…fa76   (32 bytes)
          Init   RSP  1="f3bbb50728251459"       2=d26e1248…323a   (32 bytes)
stream 3  Prompt REQ  1=session
          Prompt RSP  1=  2=
stream 5  Model  REQ  1=session 2="t1" 3= 4=
          Model  RSP  1=1
...

**Expected:** :path /free.model/Init     user-agent grpc-go/1.62.1
:path /free.model/Prompt
:path /free.model/Model

### analysis: The stuck point

free-agent.exe contains no gRPC or protobuf code — the implant that produced this traffic is a different binary that is not shipped. So the private key has to be derivable from what we do have. It is. The implant seeds its X25519 key from the victim identity we just decrypted: That assertion is the proof. Then: and every message opens with AES-GCM(key, nonce=field-12, ct||tag).

```python
username = fields['username.txt'].split(b'\\')[-1]      # b'lightlight'
seed     = sha256(username + b'_' + fields['computer_name.txt'])
#          sha256(b'lightlight_DESKTOP-DD6SS6U')
assert x25519_public(seed) == client_init_blob          # ✓
```

### analysis: The stuck point (command 2)

free-agent.exe contains no gRPC or protobuf code — the implant that produced this traffic is a different binary that is not shipped. So the private key has to be derivable from what we do have. It is. The implant seeds its X25519 key from the victim identity we just decrypted: That assertion is the proof. Then: and every message opens with AES-GCM(key, nonce=field-12, ct||tag).

```python
shared = x25519(seed, server_init_blob)
sid    = b'f3bbb50728251459'
mask   = bytes.fromhex('8cf1a7139e02d67f')
key    = sha256( sha256(bytes(v ^ mask[i % 8] for i, v in enumerate(sid))) + sha256(shared) )
```

## Source

- Repository: `silentzer0/BlackHat-MEA-Quals-2026-Writeups`
- Path: `reversing/free-agentic-tool/README.md`
- Commit: `5d4a24c41fa92d292ebdf54de5c030b1b0e54f78`
- URL: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/reversing/free-agentic-tool/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

